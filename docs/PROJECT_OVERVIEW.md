# Project Overview

## Project Goal

Build a standalone IT Risk & Compliance Tracker that demonstrates practical GRC workflows in a Flask portfolio project.

## Business Problem

Organizations need visibility into critical assets, open risks, control coverage, mitigation progress, compliance status, and management reporting.

## Target Users

- Admin: full system access and audit log review
- Risk Analyst: risk register, mappings, and mitigation work
- Control Owner: controls, mitigation updates, compliance items, and evidence
- Manager: dashboards and reports

## Core Modules

Authentication, dashboard, asset register, risk register, controls library, risk-control mapping, mitigation plans, compliance checklist, evidence records, reports, and audit logs.

## Technical Walkthrough

The Flask app registers separate Blueprints for each domain area. SQLAlchemy models define relationships between departments, users, assets, risks, controls, mitigation plans, compliance items, evidence records, and audit logs. Seed data creates a realistic local demo environment.

## Business and Technical Value

Business value comes from centralizing GRC status and ownership. Technical value comes from demonstrating Flask routing, relational modeling, role-aware views, risk scoring, Chart.js visualizations, Excel exports, and audit logging.

## Risk Scoring Logic

Risk score is impact x likelihood. Scores from 1-5 are Low, 6-10 are Medium, 11-15 are High, and 16-25 are Critical.

## Data Model Overview

Departments own users, assets, risks, controls, and compliance items. Assets have risks. Risks have mitigation plans and many-to-many control mappings. Evidence records can reference risks, controls, mitigation plans, or compliance items.

## Demo Users

- admin@example.com / admin123 / Admin
- analyst@example.com / analyst123 / Risk Analyst
- owner@example.com / owner123 / Control Owner
- manager@example.com / manager123 / Manager
