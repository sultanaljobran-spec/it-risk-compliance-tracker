# IT Risk & Compliance Tracker

A portfolio-ready Flask application for managing IT assets, risks, controls,
mitigation plans, compliance requirements, evidence records, management reports,
and audit logs.

## Project Overview

IT Risk & Compliance Tracker is a SQLite-backed governance, risk, and compliance
(GRC) web application. It simulates how an IT governance team tracks operational
risk ownership, control effectiveness, mitigation progress, compliance status,
evidence references, and management reporting in one structured system.

## Project Status

Portfolio-ready local MVP designed for GitHub review, technical demonstration, and project walkthrough.

The app includes seeded demo data, role-based access control, role-specific
dashboards, Excel report exports, and Playwright screenshot capture.

## Business Problem

Organizations need a clear way to identify IT risks, assign accountability,
monitor control coverage, track mitigation work, verify compliance requirements,
collect evidence, and communicate risk posture to management.

Without a central workflow, risk and compliance information is often fragmented
across spreadsheets, emails, and disconnected follow-up notes.

## Solution Summary

This project provides a practical IT GRC tracker built with Flask. It connects
assets, risks, controls, mitigation plans, compliance checklist items, evidence
records, reports, and audit logs through relational data models and role-aware
workflows.

## Key Features

- Session authentication with Admin, Manager, Risk Analyst, and Control Owner roles
- Role-based navigation and route-level access control
- Role-specific dashboards with scoped KPIs and Chart.js visualizations
- Asset register for systems, infrastructure, applications, and cloud services
- Risk register with automatic risk scoring and Low/Medium/High/Critical levels
- Controls library with owner, status, effectiveness, and review tracking
- Risk-control mapping with duplicate prevention
- Mitigation plan tracking with due dates, progress, status, and overdue handling
- Compliance checklist with owner, status, evidence reference, and review date
- Evidence records linked to risks, controls, mitigation plans, or compliance items
- Browser reports with Excel export through Pandas and openpyxl
- Admin-only audit logs for important system actions
- Playwright screenshot workflow for portfolio images

## User Roles

| Role | Purpose |
| --- | --- |
| Admin | Full access to all modules, records, reports, and audit logs |
| Manager | Read-only management view of risks, dashboards, and reports |
| Risk Analyst | Manages assigned risks, mitigation plans, risk-control mappings, and related evidence |
| Control Owner | Updates assigned controls, mitigation progress, compliance items, and related evidence |

## Tech Stack

- Python
- Flask
- SQLite
- SQLAlchemy
- HTML
- CSS
- Bootstrap
- Chart.js
- Pandas
- openpyxl
- Werkzeug password hashing
- Playwright

## Risk Scoring Logic

Risk score is calculated as:

```text
Risk Score = Impact x Likelihood
```

Impact and likelihood use a 1-5 scale.

| Score Range | Risk Level |
| --- | --- |
| 1-5 | Low |
| 6-10 | Medium |
| 11-15 | High |
| 16-25 | Critical |

## Role-Based Access Summary

The application uses centralized permission helpers and route-level checks so
each role sees and manages only the records appropriate to their
responsibilities.

- Admin: full access to all pages, records, reports, and audit logs.
- Manager: read-only access to dashboard, risks, and reports for management review.
- Risk Analyst: manages assigned risks, owned mitigation plans,
  risk-control mappings, and related evidence.
- Control Owner: updates assigned controls, assigned mitigation plans,
  assigned compliance items, and related evidence.

Unauthorized access returns a clean 403 Access Denied page.

## Dashboard KPIs

Admin and Manager dashboards show management-level GRC health, while Risk
Analyst and Control Owner dashboards show scoped work assigned to the signed-in
user.

Core KPI examples include:

- Total Risks
- High Risks
- Critical Risks
- Open Mitigation Plans
- Overdue Mitigation Plans
- Compliance Completion %
- Controls Needing Review
- Assigned Risks
- Assigned Controls
- Assigned Compliance Items
- Related Evidence Records

## Reports

The reports module provides browser-viewable reports with Excel export.

- Risk Register Report
- High Risk Report
- Mitigation Plan Report
- Compliance Status Report
- Controls Effectiveness Report

## Demo Users

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| manager@example.com | manager123 | Manager |
| analyst@example.com | analyst123 | Risk Analyst |
| owner@example.com | owner123 | Control Owner |

## Security Note

This is a local portfolio MVP. Passwords are hashed with Werkzeug, but demo
credentials are included for portfolio review only.

The project is not production-ready without additional security hardening such
as stronger secret management, production database configuration, HTTPS, audit
retention controls, and formal authorization testing.

## Run Locally

### Windows PowerShell

Optional PowerShell fix if script activation is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

Open:

```text
http://127.0.0.1:5000/login
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

Open:

```text
http://127.0.0.1:5000/login
```

## Project Documentation

- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Project Specification](docs/PROJECT_SPECIFICATION.md)
- [Screenshots Documentation](docs/SCREENSHOTS.md)

## Screenshots Preview

![Admin Dashboard](docs/screenshots/02-admin-dashboard.png)

Admin Dashboard: global GRC dashboard and audit visibility for the full seeded
dataset.

![Risk Register](docs/screenshots/03-risk-register.png)

Risk Register: searchable risk records with scoring, ownership, status, and due
dates.

![Risk Analyst Dashboard](docs/screenshots/13-risk-analyst-dashboard.png)

Risk Analyst Dashboard: assigned risk and mitigation ownership view.

![Control Owner Dashboard](docs/screenshots/14-control-owner-dashboard.png)

Control Owner Dashboard: assigned controls, compliance, mitigation, and evidence view.

The full screenshot walkthrough is available in
[docs/SCREENSHOTS.md](docs/SCREENSHOTS.md).

## Technical Overview

The application uses a small Flask app setup, SQLAlchemy models,
Blueprint-based route modules, Bootstrap templates, Chart.js dashboards,
Pandas/openpyxl Excel exports, and Playwright screenshots.

Permission logic is centralized in route helpers so role behavior is easy to
inspect and explain. The code is intentionally modular and beginner-friendly for
a GitHub portfolio project.

## Future Improvements

- Add pagination and advanced filters for larger registers
- Add CSV import for assets, controls, risks, and compliance requirements
- Add evidence file uploads with secure local storage
- Add per-record audit history views
- Add richer report filters and date ranges
- Add automated tests for permission rules and dashboard scopes
