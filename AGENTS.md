# Diskora — Contributor Guide

## 5. How to Run & Test It

### Requirements and setup

- Install Node.js and npm.
- Run commands from the repository root, where `package.json` and `server.js` are located.
- Install dependencies with `npm install`, or use `npm ci` for an install based on the committed lockfile.

### Run locally

1. Start the API in a terminal: `node server.js`. It listens at `http://localhost:3001`.
2. In a second terminal, start the frontend: `npm run dev`.
   - If PowerShell reports that running scripts is disabled when you run this command, use `npm.cmd run dev` instead.
3. Open the local URL printed by Vite. Stop either process with `Ctrl+C` in its terminal.

### Check changes

- Run `npm run build` to type-check and create the production bundle in `dist/`.
- `package.json` currently has no automated test script. Do not describe the build as a test suite.
- With the API running, use `Invoke-RestMethod http://localhost:3001/api/tickets` in PowerShell to list tickets. To smoke-test creation, use `Invoke-RestMethod -Method Post -Uri http://localhost:3001/api/tickets -ContentType 'application/json' -Body '{"subject":"Test issue","description":"Test description"}'`.
- The API stores mock data in `tickets.json` beside `server.js` at the repository root. The file is created when a ticket is written. Creating a test ticket changes this local data; do not commit generated/local data unless the task specifically requires it.

## 6. Team Workflow

- The three developers are **Nawar, Azize, and Hamza**. GitHub is used for source control, collaboration, pull requests, and code review.
- Create a task branch for each change; do not work directly on `main`. Use a descriptive branch name consistent with the repository's existing team branches.
- Keep commits focused and write a short message describing each change. Do not commit secrets, local environment files, dependencies, or generated build output.
- Push the task branch and open a Pull Request targeting `main`. Summarize the changes and checks performed, and request review from another team member before merging.
- Address review feedback on the same branch. Merge after review and required checks are complete; keep `main` as the shared integration branch.

## 7. Rules for the Agent

- Inspect the repository and its relevant instructions before proposing or changing code. Make a short plan before non-trivial changes.
- Work on a task branch; never make task changes directly on `main`.
- Verify file paths, scripts, and commands in the repository. Do not invent files, endpoints, or project conventions.
- Never guess, expose, or commit secrets or credentials. Use documented environment variables and keep local `.env` files out of version control.
- Keep changes within the requested scope. Preserve company data isolation in any relevant design or implementation work.
- Report what changed and which checks were actually run; do not claim checks that were not performed.
