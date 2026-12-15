# Diskora
### AI-Powered Issue Prioritization & Help Desk Platform

**Project Status:** Starting  
**Product Type:** Help Desk Platform  
**Target Market:** SaaS Companies  
**Team:** 2 Developers  
**Collaboration:** GitHub

---

## 1. Project Overview | نظرة عامة

**Diskora** is an AI-powered Help Desk platform designed specifically for SaaS companies.

The platform helps SaaS companies manage, organize, analyze, and prioritize customer-reported issues using Artificial Intelligence.

Instead of dealing with hundreds of customer complaints without knowing which ones are most important, Diskora uses AI to evaluate the severity and urgency of reported problems.

Our goal is to help companies focus on the most critical issues first, improve customer experience, and manage their support operations more efficiently.

**Core Concept: AI-Powered Issue Prioritization.**

---

## 2. The Problem | المشكلة

SaaS companies receive many customer complaints and technical issues every day.

Some problems affect only one user, while others may affect hundreds or thousands of users.

Without an effective prioritization system:
- Critical issues may be ignored or delayed.
- Companies may waste time solving less important problems.
- Similar customer complaints may be handled separately.
- Support teams may struggle to organize and assign tasks.
- Customers may not know the current status of their issues.

Diskora aims to solve these problems through AI-powered analysis and centralized issue management.

---

## 3. Our Solution | الحل

Diskora provides a centralized platform where:

1. Customers submit their problems.
2. AI analyzes the submitted issues.
3. AI evaluates the severity and urgency.
4. A priority level is automatically assigned.
5. Similar and recurring issues are grouped together.
6. Companies manage and prioritize issues through their dashboards.
7. Team members can respond to customers and work on assigned issues.

---

## 4. Account Types | أنواع الحسابات

### 4.1 Customer Account
For customers who use SaaS products.

Features:
- Submit problems using text.
- Receive a unique Ticket ID.
- Track issue status.
- View company responses.
- Receive notifications about updates.

### 4.2 Company Account
For SaaS companies managing their customers' issues.

Features:
- Dedicated company dashboard.
- View all reported issues.
- Monitor total number of issues.
- View AI-assigned priorities.
- Read AI priority explanations.
- Reply to customers inside the platform.
- Assign important issues to specific employees.
- Manage issue status.
- View recurring and grouped problems.
- Override AI-assigned priorities when necessary.

### 4.3 Diskora Team Account
For the internal Diskora team.

Features:
- Monitor platform-related issues.
- Manage Diskora updates and problems.
- Assign tasks to individual team members.
- Track team tasks and progress.

---

## 5. Core Features | المميزات الأساسية

| Feature | Description |
|---|---|
| Issue Submission | Customers submit issues using text. |
| Ticket System | Every issue has a unique Ticket ID. |
| Status Tracking | Customers track issues through a status indicator. |
| AI Priority Classification | AI evaluates issue severity and assigns priority. |
| AI Explanation | AI explains why a priority was assigned. |
| Recurring Issue Grouping | Similar issues are grouped under one Parent Issue. |
| Internal Replies | Companies communicate with customers inside Diskora. |
| Notifications | Users receive notifications about issue updates. |
| Issue Assignment | Important issues can be assigned to specific employees. |
| Company Dashboard | Each company has its own dashboard. |
| Multi-Tenant Architecture | Every company has isolated data and access. |

---

## 6. AI System | نظام الذكاء الاصطناعي

**AI Role: `classify_priority`**

The main responsibility of AI is to evaluate the severity and urgency of customer-reported issues.

### 6.1 Priority Levels

AI classifies issues into four levels:

- **Critical:** Extremely serious issues that significantly affect the service or many users.
- **High:** Important issues that negatively affect users or important functionality.
- **Medium:** Issues that affect some functionality but do not cause major disruption.
- **Low:** Minor issues with limited impact on the user experience.

### 6.2 AI Evaluation Factors

AI evaluates issues based on:

1. **Number of Affected Users:** How many users are experiencing the problem?
2. **User Experience Impact:** How severely does the problem affect the user experience?

### 6.3 AI Explanation

AI must provide a clear explanation for its priority decision.

Example:

**Assigned Priority:** Critical

**Reason:** This issue affects a large number of users and prevents them from accessing an important service feature.

### 6.4 Dynamic Priority Updates

AI should be able to reassess and update the issue priority when new information becomes available.

### 6.5 Company Control

Company users can manually override or edit the priority assigned by AI.

### 6.6 Language Support

AI must understand and analyze issue descriptions written in:
- Arabic
- English

### 6.7 Recurring Issues Detection

AI should identify similar or repeated customer problems and group them together under a single **Parent Issue**.

This helps companies understand how many customers are experiencing the same problem.

---

## 7. Main Workflow | سير العمل

### Customer-to-Company Workflow

**Step 1: Customer Submits Issue**

The customer describes the problem using text.

**Step 2: AI Analyzes the Issue**

AI analyzes the description and evaluates its severity based on the number of affected users and the impact on user experience.

**Step 3: Priority Assigned**

AI assigns one of four priority levels:

Critical / High / Medium / Low.

**Step 4: Recurring Issue Detection**

AI checks whether the submitted issue is similar to existing issues and groups it under a Parent Issue when appropriate.

**Step 5: Company Dashboard**

The company receives the issue in its dashboard, organized according to priority.

**Step 6: Issue Management**

Company team members review, assign, respond to, and resolve issues.

**Step 7: Customer Updates**

Customers receive notifications and can track their issue status.

---

## 8. Company Dashboard | لوحة تحكم الشركة

Each SaaS company has an independent dashboard.

The dashboard should display:

- Total number of issues.
- Critical, High, Medium, and Low issues.
- New and ongoing issues.
- Resolved issues.
- Issues grouped under Parent Issues.
- Assigned team members.
- Recent customer activity.

### Issue Details

Each ticket should include:

- Ticket ID.
- Issue description.
- Customer information.
- AI-assigned priority.
- AI priority explanation.
- Current status.
- Assigned employee (if applicable).
- Customer and company replies.
- Related or recurring issues.

### Priority-Based Organization

Issues should be organized so that the most important problems are visible first.

---

## 9. Multi-Tenant Architecture | استقلال الشركات

Diskora must support multiple SaaS companies on one platform.

Each company must have its own isolated environment.

Requirements:

- Every company has a separate dashboard.
- Companies can only access their own customers.
- Companies cannot view other companies' tickets.
- Customer data must remain isolated.
- Company employees can only access authorized company data.

**Important:** Data isolation is a fundamental requirement of Diskora.

---

## 10. Ticket Status System | نظام حالات التذاكر

Each ticket should have a status indicator that allows customers and companies to understand its current state.

Suggested statuses:

- Open
- In Progress
- Pending
- Resolved
- Closed

---

## 11. Team Collaboration | تعاون الفريق

Diskora is being developed by a team of two developers.

GitHub is used for:

- Source code management.
- Branch management.
- Collaboration.
- Pull Requests.
- Code reviews.
- Tracking development progress.

Each team member should have their own assigned development tasks.

---

## 12. UI/UX Design Requirements

The platform should follow a **Modern & Minimal** design approach.

Design requirements:

- Responsive design for desktop and mobile.
- Clean and simple interfaces.
- Easy navigation.
- Clear priority indicators.
- Modern dashboards.
- Consistent design across all account types.

---

## 13. Project Vision | رؤية المشروع

Our vision is to make Diskora an intelligent issue management platform that helps SaaS companies understand their customers' problems, identify critical issues, and make better decisions using Artificial Intelligence.

**Diskora — Understand Issues. Prioritize Impact. Improve Experiences.**

---

## 14. Project Development Status

**Current Status:** Project Starting

The project is currently in its initial development stage.

Features and requirements described in this document represent the planned product specifications, not necessarily completed functionality.

---

## 15. How to Run and Check Locally

### Prerequisites

- Install Node.js and npm. The frontend uses Vite, React, and TypeScript; the local API uses Node.js built-in modules.
- Run commands from the repository root, where `package.json` and `server.js` are located.

### Install and Run

1. Install JavaScript dependencies once with `npm install` (or `npm ci` to install exactly from the lockfile).
2. In a terminal at the repository root, start the API with `node server.js`. It listens at `http://localhost:3001`.
3. In a second terminal at the repository root, start the frontend with `npm run dev`. Open the local URL printed by Vite in the terminal.
4. Stop either process with `Ctrl+C` in its terminal.

### Available Checks

- `npm run build` runs the TypeScript project build and creates the Vite production bundle in `dist/`.
- There is currently no automated test script in `package.json`. Do not describe the build as a test suite.
- For a basic API smoke check, with the API running, use PowerShell: `Invoke-RestMethod http://localhost:3001/api/tickets` to list tickets. A valid create request can be checked with `Invoke-RestMethod -Method Post -Uri http://localhost:3001/api/tickets -ContentType 'application/json' -Body '{"subject":"Test issue","description":"Test description"}'`. Creating a ticket changes the local mock data file.
- The API stores mock ticket data in `tickets.json` beside `server.js` (the repository root). The server creates this file when a ticket is written; it is not the production database. Keep generated/local data out of commits unless the task explicitly requires a fixture.

## 16. Team Workflow

- Work on a task branch, not directly on `main`. Use a descriptive branch name; the repository currently has branches such as `azize` and `docs/nawars-Agents-section`, so follow the team's agreed naming style for new work.
- Keep commits focused on one task and write a short message describing the change. Do not commit secrets, local environment files, dependencies, or generated build output.
- Push the task branch and open a Pull Request targeting `main`. Summarize the change and the checks performed, then request review from the other developer before merging.
- Resolve review feedback on the same branch. Merge only after review and required checks are complete; keep `main` as the shared integration branch.
- The README identifies Azize as a team member. The branch history includes Nawar's work; confirm the current team roster and reviewer assignments with the project team rather than treating branch names as an authoritative roster.

## 17. Rules for the AI Agent

- Inspect the repository and relevant instructions before proposing or changing code.
- State a short plan before making non-trivial changes; ask only for product decisions that cannot be established from the repository.
- Never make task changes directly on `main`; use a task branch.
- Verify file paths, scripts, and commands in the repository before referring to them. Do not invent files, endpoints, or project conventions.
- Never guess, print, or commit secrets or credentials. Use documented environment variables and keep local `.env` files out of version control.
- Keep changes within the requested scope, and report what changed and which checks were actually run.

