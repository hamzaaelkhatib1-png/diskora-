import os
import secrets
import sqlite3
from functools import wraps
from pathlib import Path

from flask import Flask, abort, flash, g, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

BASE = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("DESKORA_DB", BASE / "instance" / "deskora.sqlite3"))
def local_secret():
    configured = os.environ.get("DESKORA_SECRET")
    if configured:
        return configured
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    secret_file = DB_PATH.parent / "session_secret"
    if not secret_file.exists():
        secret_file.write_text(secrets.token_hex(32), encoding="utf-8")
    return secret_file.read_text(encoding="utf-8").strip()

app = Flask(__name__)
app.secret_key = local_secret()
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

PLANS = [("starter", "Starter", 19, "For a small support team"), ("growth", "Growth", 49, "For growing teams"), ("scale", "Scale", 99, "For busy support teams")]


def db():
    if "db" not in g:
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    conn = g.pop("db", None)
    if conn:
        conn.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript("""
    PRAGMA foreign_keys=ON;
    CREATE TABLE IF NOT EXISTS companies(id INTEGER PRIMARY KEY, name TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL REFERENCES companies(id) ON DELETE CASCADE, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE COLLATE NOCASE, password_hash TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('admin','agent')), active INTEGER NOT NULL DEFAULT 1);
    CREATE TABLE IF NOT EXISTS subscriptions(id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL REFERENCES companies(id) ON DELETE CASCADE, plan TEXT NOT NULL, monthly_price INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'active', created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS conversations(id INTEGER PRIMARY KEY, company_id INTEGER NOT NULL REFERENCES companies(id) ON DELETE CASCADE, customer TEXT NOT NULL, sender TEXT NOT NULL, channel TEXT NOT NULL, subject TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open', priority TEXT NOT NULL DEFAULT 'normal', language TEXT NOT NULL DEFAULT 'en', updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY, conversation_id INTEGER NOT NULL REFERENCES conversations(id) ON DELETE CASCADE, user_id INTEGER REFERENCES users(id), kind TEXT NOT NULL CHECK(kind IN ('incoming','reply','note')), body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE INDEX IF NOT EXISTS conv_company ON conversations(company_id, status, updated_at);
    CREATE INDEX IF NOT EXISTS msg_conv ON messages(conversation_id, id);
    """)
    conn.commit()
    conn.close()


def current_user():
    if "user" not in g:
        g.user = db().execute("SELECT * FROM users WHERE id=? AND active=1", (session.get("uid"),)).fetchone() if session.get("uid") else None
    return g.user


@app.before_request
def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(24)
    if request.method == "POST" and request.form.get("csrf") != session.get("csrf"):
        abort(400)


@app.context_processor
def inject_globals():
    person = current_user()
    company = db().execute("SELECT name FROM companies WHERE id=?", (person["company_id"],)).fetchone() if person else None
    return {"user": person, "company_name": company["name"] if company else None, "csrf": session.get("csrf"), "plans": PLANS}


def login_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if not current_user():
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapped


def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapped(*args, **kwargs):
        if current_user()["role"] != "admin":
            abort(403)
        return fn(*args, **kwargs)
    return wrapped


@app.route("/")
def index():
    return redirect(url_for("inbox") if current_user() else url_for("register"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user():
        return redirect(url_for("inbox"))
    if request.method == "POST":
        name, company = request.form.get("name", "").strip(), request.form.get("company", "").strip()
        email, password, plan_id = request.form.get("email", "").strip().lower(), request.form.get("password", ""), request.form.get("plan", "")
        plan = next((p for p in PLANS if p[0] == plan_id), None)
        if not name or not company or not plan or len(password) < 8:
            flash("Complete all fields and use a password with at least 8 characters.", "error")
        else:
            conn = db()
            try:
                with conn:
                    cur = conn.execute("INSERT INTO companies(name) VALUES(?)", (company,))
                    cid = cur.lastrowid
                    conn.execute("INSERT INTO users(company_id,name,email,password_hash,role) VALUES(?,?,?,?, 'admin')", (cid, name, email, generate_password_hash(password)))
                    conn.execute("INSERT INTO subscriptions(company_id,plan,monthly_price) VALUES(?,?,?)", (cid, plan[1], plan[2]))
                    for customer, sender, channel, subject, msg, priority, lang in [
                        ("Maya Hassan", "maya@example.test", "WhatsApp", "Order delivery update", "My order was supposed to arrive yesterday. Could you check?", "high", "en"),
                        ("Omar Khalil", "+962 7 9000 1234", "Telegram", "استفسار عن المنتج", "هل المنتج متوفر باللون الأزرق؟", "normal", "ar"),
                        ("Lina Haddad", "lina@example.test", "Email", "Refund request", "I would like to ask about your return policy.", "normal", "en")]:
                        cv = conn.execute("INSERT INTO conversations(company_id,customer,sender,channel,subject,priority,language) VALUES(?,?,?,?,?,?,?)", (cid, customer, sender, channel, subject, priority, lang))
                        conn.execute("INSERT INTO messages(conversation_id,kind,body) VALUES(?, 'incoming', ?)", (cv.lastrowid, msg))
                session.clear()
                session["uid"] = conn.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone()[0]
                session["csrf"] = secrets.token_urlsafe(24)
                return redirect(url_for("inbox"))
            except sqlite3.IntegrityError:
                flash("An account with this email already exists.", "error")
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        row = db().execute("SELECT * FROM users WHERE email=? COLLATE NOCASE AND active=1", (request.form.get("email", "").strip(),)).fetchone()
        if row and check_password_hash(row["password_hash"], request.form.get("password", "")):
            session.clear(); session["uid"] = row["id"]; session["csrf"] = secrets.token_urlsafe(24)
            return redirect(url_for("inbox"))
        flash("Email or password was not recognized.", "error")
    return render_template("login.html")


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.get("/inbox")
@login_required
def inbox():
    clauses, values = ["company_id=?"], [current_user()["company_id"]]
    for key in ("status", "channel", "priority"):
        value = request.args.get(key, "")
        if value:
            clauses.append(key + "=?"); values.append(value)
    convs = db().execute("SELECT c.*, (SELECT body FROM messages WHERE conversation_id=c.id ORDER BY id DESC LIMIT 1) preview, (SELECT created_at FROM messages WHERE conversation_id=c.id ORDER BY id DESC LIMIT 1) last_message FROM conversations c WHERE " + " AND ".join(clauses) + " ORDER BY c.updated_at DESC,c.id DESC", values).fetchall()
    selected = request.args.get("conversation", type=int) or (convs[0]["id"] if convs else None)
    conversation = db().execute("SELECT * FROM conversations WHERE id=? AND company_id=?", (selected, current_user()["company_id"])).fetchone() if selected else None
    messages = db().execute("SELECT m.*,u.name author FROM messages m LEFT JOIN users u ON u.id=m.user_id WHERE conversation_id=? ORDER BY m.id", (selected,)).fetchall() if conversation else []
    return render_template("inbox.html", conversations=convs, conversation=conversation, messages=messages, filters=request.args)


def owned_conversation(cid):
    row = db().execute("SELECT * FROM conversations WHERE id=? AND company_id=?", (cid, current_user()["company_id"])).fetchone()
    if not row: abort(404)
    return row


@app.post("/conversation/<int:cid>/message")
@login_required
def send_message(cid):
    owned_conversation(cid)
    body = request.form.get("body", "").strip()
    kind = "note" if request.form.get("kind") == "note" else "reply"
    if body:
        conn = db()
        conn.execute("INSERT INTO messages(conversation_id,user_id,kind,body) VALUES(?,?,?,?)", (cid, current_user()["id"], kind, body))
        conn.execute("UPDATE conversations SET updated_at=CURRENT_TIMESTAMP WHERE id=?", (cid,)); conn.commit()
    return redirect(url_for("inbox", conversation=cid))


@app.post("/conversation/<int:cid>/update")
@login_required
def update_conversation(cid):
    owned_conversation(cid)
    status = request.form.get("status", "open")
    priority = request.form.get("priority", "normal")
    if status not in ("open", "pending", "closed") or priority not in ("low", "normal", "high"): abort(400)
    db().execute("UPDATE conversations SET status=?,priority=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (status, priority, cid)); db().commit()
    return redirect(url_for("inbox", conversation=cid))


@app.route("/team", methods=["GET", "POST"])
@admin_required
def team():
    if request.method == "POST":
        name, email, password = request.form.get("name", "").strip(), request.form.get("email", "").strip().lower(), request.form.get("password", "")
        if not name or not email or len(password) < 8: flash("Complete the fields; password must have at least 8 characters.", "error")
        else:
            try:
                db().execute("INSERT INTO users(company_id,name,email,password_hash,role) VALUES(?,?,?,?, 'agent')", (current_user()["company_id"], name, email, generate_password_hash(password))); db().commit(); flash("Agent account created.", "success")
            except sqlite3.IntegrityError: flash("That email already has an account.", "error")
    members = db().execute("SELECT id,name,email,role,active FROM users WHERE company_id=? ORDER BY role,name", (current_user()["company_id"],)).fetchall()
    return render_template("team.html", members=members)


@app.post("/team/<int:uid>/toggle")
@admin_required
def toggle_agent(uid):
    conn = db()
    target = conn.execute("SELECT * FROM users WHERE id=? AND company_id=? AND role='agent'", (uid, current_user()["company_id"])).fetchone()
    if not target: abort(404)
    conn.execute("UPDATE users SET active=? WHERE id=?", (0 if target["active"] else 1, uid)); conn.commit()
    return redirect(url_for("team"))


@app.get("/channels")
@login_required
def channels(): return render_template("channels.html")


@app.post("/simulate")
@login_required
def simulate():
    channel = request.form.get("channel", "WhatsApp")
    if channel not in ("WhatsApp", "Email", "Telegram"): abort(400)
    customer = request.form.get("customer", "").strip() or "Sample customer"
    message = request.form.get("message", "").strip() or "This is a locally simulated incoming message. No external channel is connected."
    sender = "demo@example.test" if channel == "Email" else "@sample_customer"
    conn = db(); cur = conn.execute("INSERT INTO conversations(company_id,customer,sender,channel,subject) VALUES(?,?,?,?,?)", (current_user()["company_id"], customer, sender, channel, "Simulated incoming message"))
    conn.execute("INSERT INTO messages(conversation_id,kind,body) VALUES(?, 'incoming', ?)", (cur.lastrowid, message)); conn.commit()
    return redirect(url_for("inbox", conversation=cur.lastrowid))


@app.get("/health")
def health(): return {"status": "ok"}


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=False)
