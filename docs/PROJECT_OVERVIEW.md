# Project Overview

## Project Goal

Build a standalone IT Risk & Compliance Tracker that demonstrates practical
governance, risk, and compliance workflows in a Flask portfolio project.

The project focuses on showing how IT teams can track risk ownership, control
coverage, mitigation plans, compliance status, evidence records, reports, and
audit logs through a clear relational web application.

## Business Problem

IT governance teams need visibility into critical systems, open risks, overdue
mitigation work, control effectiveness, compliance gaps, and management
reporting.

When these activities are tracked manually or across disconnected spreadsheets,
it becomes difficult to understand who owns each risk, which controls are active,
what evidence exists, and which items need follow-up.

## Target Users

- Admin: manages all data, reviews audit logs, and has full access to the
  application.
- Manager: reviews high-level risk exposure, mitigation progress, compliance
  health, and reports.
- Risk Analyst: manages assigned risks, maps controls, tracks mitigation work,
  and adds related evidence.
- Control Owner: updates assigned controls, mitigation progress, compliance
  items, and related evidence.

## Core Modules

- Authentication and session management
- Role-based access control
- Role-specific dashboards and KPIs
- Asset register
- Risk register
- Controls library
- Risk-control mapping
- Mitigation plans
- Compliance checklist
- Evidence records
- Browser reports and Excel exports
- Audit logs
- Playwright screenshot capture

## Data Model Overview

The application uses SQLAlchemy models to represent the main GRC workflow.

- User: authenticated user with a role and optional department.
- Department: business or IT area connected to users, assets, risks, controls,
  and compliance items.
- Asset: system, application, infrastructure, endpoint, or cloud service that
  may carry risk.
- Risk: risk record linked to an asset, department, owner, score, level, and status.
- Control: safeguard used to reduce or manage risks.
- RiskControl: many-to-many mapping between risks and controls.
- MitigationPlan: action plan linked to a risk with owner, due date, progress,
  and status.
- ComplianceItem: checklist requirement with owner, status, evidence reference,
  and review date.
- EvidenceRecord: reference or proof linked to a risk, control, mitigation plan,
  or compliance item.
- AuditLog: record of important system actions.

## Risk Scoring Logic

Risk score is calculated as:

```text
Risk Score = Impact x Likelihood
```

Impact and likelihood use a 1-5 scale.

- 1-5: Low
- 6-10: Medium
- 11-15: High
- 16-25: Critical

The score and risk level are recalculated when risk records are created or updated.

## Role-Based Access Explanation

The app uses centralized permission helpers to keep role behavior consistent
across routes and templates.

- Admin can access and manage everything, including audit logs.
- Manager has a read-only management view with dashboard, risks, and reports.
- Risk Analyst can create and edit assigned risks, manage mitigation plans for
  owned risks, map controls to risks, and add related evidence.
- Control Owner can update assigned controls, assigned mitigation plans,
  assigned compliance items, and related evidence.

Unauthorized access returns a clean 403 Access Denied page.

## Dashboard Scope by Role

- Admin: global GRC dashboard and audit visibility across the full dataset,
  including risk exposure, mitigation progress, compliance health, control
  effectiveness, reports, and audit logs.
- Manager: management-level read-only view focused on high-risk exposure,
  mitigation progress, compliance status, and controls needing review.
- Risk Analyst: assigned risk and mitigation ownership view scoped to risks and
  mitigation plans owned by the signed-in analyst.
- Control Owner: assigned controls, compliance, mitigation, and evidence view
  scoped to records owned by or related to the signed-in control owner.

## Technical Walkthrough

The Flask app registers route Blueprints for the main modules: authentication,
dashboard, assets, risks, controls, mitigation plans, compliance, evidence, and
reports. SQLAlchemy relationships connect the GRC entities so dashboards and
reports can summarize risk posture from the underlying database.

The dashboard layer scopes KPIs and charts by role. Admin and Manager users see
global or management-level summaries, while Risk Analysts and Control Owners see
only work assigned or related to them. Reports use Pandas and openpyxl to export
browser data into Excel workbooks.

The seed command resets the SQLite database and creates realistic demo data:

```powershell
python -m flask --app app init-db
```

## Business and Technical Value

Business value:

- Centralizes risk, control, mitigation, compliance, and evidence tracking.
- Improves visibility into high-risk items and overdue follow-up.
- Clarifies ownership across analysts, control owners, managers, and admins.
- Provides management-ready reports and dashboard summaries.

Technical value:

- Demonstrates Flask routing, templates, sessions, and Blueprints.
- Uses SQLAlchemy models and relationships for a relational GRC workflow.
- Implements role-based access control and route-level permission checks.
- Shows Chart.js dashboard visualizations with scoped role data.
- Exports reports to Excel with Pandas and openpyxl.
- Includes Playwright-based screenshot automation for portfolio documentation.

## Demo Users

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| manager@example.com | manager123 | Manager |
| analyst@example.com | analyst123 | Risk Analyst |
| owner@example.com | owner123 | Control Owner |
