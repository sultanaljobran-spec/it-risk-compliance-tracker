# IT Risk & Compliance Tracker

Portfolio-ready Flask MVP for tracking IT assets, risks, controls, mitigation plans, compliance requirements, evidence records, reports, and audit logs.

## Project Status

Complete working MVP for local demonstration and GitHub screenshots.

## Business Problem

IT governance teams need a structured way to identify risks, assign owners, map controls, track mitigation progress, monitor compliance, and produce management reports.

## Solution Summary

This app connects asset inventory, risk scoring, controls, mitigation plans, compliance checklist items, evidence references, dashboards, Excel reports, and audit logs in one SQLite-backed Flask project.

## Key Features

- Session authentication with Admin, Risk Analyst, Control Owner, and Manager roles
- Role-aware dashboard KPIs and Chart.js visuals
- Asset, risk, control, mitigation, compliance, and evidence registers
- Risk score = impact x likelihood, with automatic Low/Medium/High/Critical levels
- Risk-control mapping with duplicate prevention
- Browser reports with Excel export through Pandas/openpyxl
- Admin-only audit log page
- Seed data with realistic IT GRC examples

## Demo Users

| Email | Password | Role |
|---|---|---|
| admin@example.com | admin123 | Admin |
| analyst@example.com | analyst123 | Risk Analyst |
| owner@example.com | owner123 | Control Owner |
| manager@example.com | manager123 | Manager |

## Tech Stack

Python, Flask, SQLite, SQLAlchemy, Bootstrap, Chart.js, Pandas, openpyxl, Werkzeug password hashing, Playwright.

## Database Entities

User, Department, Asset, Risk, Control, RiskControl, MitigationPlan, ComplianceItem, EvidenceRecord, AuditLog.

## Risk Scoring

Impact and likelihood use a 1-5 scale. The risk score is impact x likelihood.

- 1-5: Low
- 6-10: Medium
- 11-15: High
- 16-25: Critical

## Dashboard KPIs

The dashboard shows total risks, high and critical risks, open and overdue mitigation plans, compliance completion, controls needing review, and role-specific assigned work.

## Reports

- Risk Register Report
- High Risk Report
- Mitigation Plan Report
- Compliance Status Report
- Controls Effectiveness Report

Each report includes an Excel export button.

## Run Locally

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

Open http://127.0.0.1:5000/login.

## Screenshots

Screenshot placeholders and capture guidance are in [docs/SCREENSHOTS.md](docs/SCREENSHOTS.md). Generated screenshots are stored in `docs/screenshots/`.

## Project Documentation

- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Screenshots](docs/SCREENSHOTS.md)

## Technical Overview

The app uses a small Flask application factory, SQLAlchemy models, Blueprint-based routes, Bootstrap templates, Chart.js dashboard cards, and Pandas Excel exports. The code is intentionally beginner-friendly and modular for technical review.

## Security Note

This is a local portfolio MVP. Passwords are hashed with Werkzeug, but the demo accounts and development secret are not production credentials.

## Future Improvements

- Richer role permissions per record owner
- Pagination for large registers
- CSV import for assets and controls
- More detailed audit history on record detail pages
- Optional file upload workflow for evidence
