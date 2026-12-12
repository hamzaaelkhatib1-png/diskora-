Team: Deskora Squad

# Deskora Version 0

Deskora is a locally runnable Sprint 1 customer support workspace. This Version 0 includes company registration, monthly plan selection, a shared inbox, agent accounts, bilingual message composition, and simulated WhatsApp, Email, and Telegram intake.

## Run locally

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). On macOS or Linux, activate the environment with `source .venv/bin/activate` instead.

The SQLite database and locally generated session key are created in `instance/` on first run. Keep this folder to retain local accounts and conversations. Set `DESKORA_DB` to change the database path, `DESKORA_SECRET` to supply a session secret, or `PORT` to change the port. Do not use the development defaults for a public deployment.

## First use

Create a company workspace from the registration page. The first account is the company admin. An admin can create agent accounts on the Team page; each user signs in with the email and password set for them. Registration seeds sample conversations so the inbox is ready to explore. Use Channels to add more simulated messages.

Plan labels and monthly prices are illustrative demo values. Messages sent from the inbox are saved as replies in the local database. Channel simulators do not connect to external providers or deliver messages. Provider setup, final plan limits and pricing, reassignment rules, and attachment support are not implemented in this version.

## Included

- Flask server-rendered web app with SQLite persistence.
- Company-scoped users, subscriptions, conversations, and messages.
- Admin and agent roles, password hashing, session protection, and CSRF checks on forms.
- Inbox filtering, status and priority updates, internal notes, and simulated replies.
- Responsive Arabic/English direction toggle and mobile-friendly layouts.
