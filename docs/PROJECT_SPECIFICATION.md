# Project Specification

## Project Goal

Build a portfolio-ready IT Risk & Compliance Tracker that demonstrates how IT
governance teams manage risk registers, assets, controls, mitigation plans,
compliance status, evidence records, dashboards, management reports, and audit
logs.

## Business Problem

Organizations need a structured way to identify IT risks, assign ownership, map
controls, track mitigation progress, monitor compliance status, and report
high-risk items to management.

## Solution Summary

The application provides a database-backed Flask workflow for managing IT risk
and compliance activities. It connects assets, risks, controls, mitigation
plans, compliance requirements, evidence records, reports, and audit logs in one
local portfolio project.

## Target Users

- Admin: manages all records, reports, and audit logs.
- Manager: reviews dashboards, high-risk items, compliance summaries, and
  reports.
- Risk Analyst: creates and updates assigned risks, maps controls, and tracks
  mitigation plans.
- Control Owner: updates assigned controls, mitigation progress, compliance
  status, and evidence records.

## Core Modules

1. Authentication and role-based access
2. Dashboard and KPI reporting
3. IT asset and application register
4. Risk register
5. Controls library
6. Risk-control mapping
7. Mitigation plans
8. Compliance checklist
9. Evidence records
10. Management reports
11. Excel exports
12. Audit logs

## Tech Stack

- Python
- Flask
- SQLite
- SQLAlchemy
- HTML
- CSS
- Bootstrap
- JavaScript
- Chart.js
- Pandas
- openpyxl
- Werkzeug password hashing
- Playwright

## User Roles

### Admin

Admin users can access and manage all pages, records, reports, and audit logs.

### Manager

Manager users have a read-only management view of dashboards, risk summaries,
and reports.

### Risk Analyst

Risk Analyst users manage assigned risks, risk-control mappings, mitigation
plans linked to their risks, and related evidence.

### Control Owner

Control Owner users update assigned controls, assigned mitigation plans,
assigned compliance items, and related evidence.

## Main Entities

- User
- Department
- Asset
- Risk
- Control
- RiskControl
- MitigationPlan
- ComplianceItem
- EvidenceRecord
- AuditLog

## IT Asset Register

Assets represent systems, applications, infrastructure, cloud services, or IT
resources that may carry risk.

Asset fields:

- Asset Name
- Asset Type
- Department
- Owner
- Criticality
- Status
- Description

Asset types:

- Business Application
- Server
- Database
- Network Device
- Endpoint
- Cloud Service

Criticality levels:

- Low
- Medium
- High
- Critical

## Risk Register

Risk fields:

- Risk Title
- Risk Description
- Related Asset
- Department
- Risk Category
- Impact
- Likelihood
- Risk Score
- Risk Level
- Risk Owner
- Status
- Due Date
- Created Date
- Updated Date

Risk categories:

- Access Control
- Data Protection
- Business Continuity
- Change Management
- Asset Management
- Logging and Monitoring
- Backup and Recovery
- Third-Party Risk

Risk statuses:

- Open
- In Progress
- Mitigated
- Accepted
- Closed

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

## Controls Library

Controls are safeguards used to reduce or manage risks.

Control fields:

- Control Name
- Control Category
- Description
- Owner
- Status
- Effectiveness
- Review Date

Control categories:

- Preventive
- Detective
- Corrective
- Administrative
- Technical

Control statuses:

- Active
- Needs Review
- Ineffective
- Retired

Effectiveness values:

- Strong
- Moderate
- Weak
- Not Tested

## Risk-Control Mapping

A risk can be linked to multiple controls, and a control can support multiple
risks. This mapping shows how risks are managed through safeguards such as MFA,
access reviews, backup verification, audit logging, patch management, change
approvals, and incident response procedures.

## Mitigation Plans

Mitigation plan fields:

- Related Risk
- Action Plan
- Owner
- Due Date
- Status
- Progress Percentage
- Notes

Mitigation statuses:

- Not Started
- In Progress
- Completed
- Overdue

## Compliance Checklist

Compliance items track internal IT governance requirements.

Compliance fields:

- Requirement
- Category
- Department
- Owner
- Status
- Evidence Reference
- Review Date
- Notes

Compliance categories:

- Access Control
- Backup and Recovery
- Incident Response
- Asset Management
- Change Management
- Business Continuity
- Logging and Monitoring

Compliance statuses:

- Compliant
- Partially Compliant
- Non-Compliant
- Not Reviewed

## Evidence Records

Evidence records document proof or references related to risks, controls,
mitigation plans, or compliance items.

Evidence fields:

- Evidence Title
- Related Type
- Related Record
- Evidence Type
- Reference
- Notes
- Added By
- Added Date

Evidence types:

- Screenshot
- Policy Reference
- Report
- Review Note
- System Record

## Dashboard KPIs

Dashboard KPIs vary by role and scope. Common examples include:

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

Reports are viewable in the browser and exportable to Excel.

- Risk Register Report
- High Risk Report
- Mitigation Plan Report
- Compliance Status Report
- Controls Effectiveness Report

## Audit Logs

Major system actions create audit log records, including:

- Risk created
- Risk updated
- Risk status changed
- Control created
- Control updated
- Mitigation plan updated
- Compliance status changed
- Evidence record added
- Report exported
- Database seeded

## Demo Users

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| manager@example.com | manager123 | Manager |
| analyst@example.com | analyst123 | Risk Analyst |
| owner@example.com | owner123 | Control Owner |

## Technical Walkthrough

The project demonstrates how an Information Systems solution can support IT
governance and risk management workflows. It connects assets, risks, controls,
mitigation plans, compliance records, evidence, dashboards, reports, and audit
logs through a relational Flask application.

## Business and Technical Value

From a business perspective, the platform improves visibility over IT risks,
high-priority issues, mitigation ownership, control effectiveness, compliance
status, and management reporting.

From a technical perspective, the project demonstrates Flask routing,
SQLAlchemy relationships, role-based access, risk scoring logic, dashboard
analytics, Excel exports, and structured audit logging.

## Implementation Scope

The application is intentionally scoped as a local portfolio MVP. It uses
SQLite, Bootstrap, Chart.js, Pandas, openpyxl, and Playwright to keep the
implementation modular, explainable, and suitable for GitHub review.
