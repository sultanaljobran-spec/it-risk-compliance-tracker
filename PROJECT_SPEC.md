\# IT Risk \& Compliance Tracker



\## Project Goal



Build a portfolio-ready IT risk and compliance tracking platform that simulates how IT governance teams manage assets, risk registers, controls, mitigation plans, compliance status, evidence records, dashboards, management reports, and audit logs.



\## Business Problem



Organizations need a structured way to identify IT risks, assign risk owners, map controls, track mitigation progress, monitor compliance status, and report high-risk items to management.



\## Solution Summary



This project provides a database-backed Flask web application for managing IT risks and compliance workflows. It connects IT assets, risks, controls, mitigation plans, compliance requirements, evidence records, and reports in one structured platform.



\## Target Users



\- Admin: manages users, departments, assets, risks, controls, compliance items, reports, and audit logs.

\- Risk Analyst: creates and updates risks, maps controls, and tracks mitigation plans.

\- Control Owner: updates control effectiveness, mitigation progress, and evidence records.

\- Manager: reviews dashboards, high-risk items, compliance status, and reports.



\## Core Modules



1\. Authentication and role-based access

2\. Dashboard and KPI reporting

3\. IT asset and application register

4\. Risk register

5\. Controls library

6\. Risk-control mapping

7\. Mitigation plans

8\. Compliance checklist

9\. Evidence records

10\. Management reports

11\. Excel exports

12\. Audit logs



\## Tech Stack



\- Python

\- Flask

\- SQLite

\- SQLAlchemy

\- HTML

\- CSS

\- Bootstrap

\- JavaScript

\- Chart.js

\- Pandas

\- openpyxl

\- Werkzeug password hashing

\- Playwright for screenshots



\## User Roles



\### Admin



Can access all pages and manage users, departments, assets, risks, controls, mitigation plans, compliance items, evidence records, reports, and audit logs.



\### Risk Analyst



Can create and update risks, assign risk owners, map controls, and manage mitigation plans.



\### Control Owner



Can update assigned controls, mitigation progress, evidence records, and compliance item status.



\### Manager



Can view dashboard, high-risk items, compliance summaries, and reports.



\## Main Entities



\- Users

\- Departments

\- Assets

\- Risks

\- Controls

\- Risk Controls

\- Mitigation Plans

\- Compliance Items

\- Evidence Records

\- Audit Logs



\## IT Asset Register



Assets represent systems, applications, infrastructure, or IT resources that may have risks.



Asset fields:



\- Asset Name

\- Asset Type

\- Department

\- Owner

\- Criticality

\- Status

\- Description



Asset Types:



\- Business Application

\- Server

\- Database

\- Network Device

\- Endpoint

\- Cloud Service



Criticality:



\- Low

\- Medium

\- High

\- Critical



\## Risk Register



Risk fields:



\- Risk Title

\- Risk Description

\- Related Asset

\- Department

\- Risk Category

\- Impact

\- Likelihood

\- Risk Score

\- Risk Level

\- Risk Owner

\- Status

\- Due Date

\- Created Date

\- Updated Date



Risk Categories:



\- Access Control

\- Data Protection

\- Business Continuity

\- Change Management

\- Asset Management

\- Logging and Monitoring

\- Backup and Recovery

\- Third-Party Risk



Risk Statuses:



\- Open

\- In Progress

\- Mitigated

\- Accepted

\- Closed



\## Risk Scoring Logic



Risk Score = Impact × Likelihood



Impact and Likelihood use a 1 to 5 scale.



Risk Level:



\- 1-5: Low

\- 6-10: Medium

\- 11-15: High

\- 16-25: Critical



\## Controls Library



Controls are safeguards used to reduce or manage risks.



Control fields:



\- Control Name

\- Control Category

\- Description

\- Owner

\- Status

\- Effectiveness

\- Review Date



Control Categories:



\- Preventive

\- Detective

\- Corrective

\- Administrative

\- Technical



Control Statuses:



\- Active

\- Needs Review

\- Ineffective

\- Retired



Effectiveness:



\- Strong

\- Moderate

\- Weak

\- Not Tested



\## Risk-Control Mapping



A risk can be linked to multiple controls. A control can support multiple risks.



This helps show how risks are being managed through safeguards such as MFA, access reviews, backup verification, audit logging, patch management, change approvals, and incident response procedures.



\## Mitigation Plans



Mitigation plan fields:



\- Related Risk

\- Action Plan

\- Owner

\- Due Date

\- Status

\- Progress Percentage

\- Notes



Statuses:



\- Not Started

\- In Progress

\- Completed

\- Overdue



\## Compliance Checklist



Compliance items track internal IT governance requirements.



Compliance fields:



\- Requirement

\- Category

\- Department

\- Owner

\- Status

\- Evidence Reference

\- Review Date

\- Notes



Categories:



\- Access Control

\- Backup and Recovery

\- Incident Response

\- Asset Management

\- Change Management

\- Business Continuity

\- Logging and Monitoring



Statuses:



\- Compliant

\- Partially Compliant

\- Non-Compliant

\- Not Reviewed



\## Evidence Records



Evidence records document proof or references related to risks, controls, mitigation plans, or compliance items.



Evidence fields:



\- Evidence Title

\- Related Type

\- Related Record

\- Evidence Type

\- Reference

\- Notes

\- Added By

\- Added Date



Evidence Types:



\- Screenshot

\- Policy Reference

\- Report

\- Review Note

\- System Record



\## Dashboard KPIs



\- Total Risks

\- High Risks

\- Critical Risks

\- Open Mitigation Plans

\- Overdue Mitigation Plans

\- Compliance Completion Percentage

\- Controls Needing Review

\- Risks by Level

\- Risks by Category

\- Risks by Department

\- Mitigation Plans by Status

\- Compliance Status Overview

\- Controls by Effectiveness



\## Reports



\- Risk Register Report

\- High Risk Report

\- Mitigation Plan Report

\- Compliance Status Report

\- Controls Effectiveness Report



Each report should be viewable in the browser and exportable to Excel.



\## Audit Logs



Major actions should create audit logs:



\- Risk created

\- Risk updated

\- Risk status changed

\- Control created

\- Control updated

\- Mitigation plan updated

\- Compliance status changed

\- Evidence record added

\- Report exported

\- Database seeded



\## Demo Users



\- admin@example.com / admin123 / Admin

\- analyst@example.com / analyst123 / Risk Analyst

\- owner@example.com / owner123 / Control Owner

\- manager@example.com / manager123 / Manager



\## Technical Walkthrough



This project demonstrates how an Information Systems solution can support IT governance and risk management workflows. It connects assets, risks, controls, mitigation plans, compliance records, evidence, dashboards, reports, and audit logs through a relational database-backed Flask application.



The implementation should stay modular, beginner-friendly, and easy to explain during technical review. The focus is practical GRC workflow design, not advanced cybersecurity monitoring or real-time threat detection.



\## Business and Technical Value



From a business perspective, the platform improves visibility over IT risks, high-priority issues, mitigation ownership, control effectiveness, compliance status, and management reporting.



From a technical perspective, the project demonstrates Flask routing, SQLAlchemy relationships, role-based access, risk scoring logic, dashboard analytics, Excel exports, and structured audit logging.



\## Development Guidelines



\- Build a standalone project.

\- Do not depend on the previous Enterprise IT Operations project.

\- Keep the UI clean and professional.

\- Keep the code modular and easy to explain.

\- Use SQLite for local development.

\- Use Bootstrap for UI.

\- Use Chart.js for dashboards.

\- Use Pandas/openpyxl for Excel exports.

\- Do not add React, Docker, AWS, external APIs, SIEM integrations, vulnerability scanners, or AI features in the first version.

