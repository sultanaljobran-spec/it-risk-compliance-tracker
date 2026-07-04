# Screenshots

Generated screenshots are stored in `docs/screenshots/`. They are captured at
1920x1080 with Playwright and show the main GRC workflows by role.

Run the screenshot capture script while the Flask app is running at
`http://127.0.0.1:5000`:

```powershell
python scripts\capture_screenshots.py
```

## Dashboard Role Differences

- Admin Dashboard: global GRC visibility across risks, controls, mitigation
  plans, compliance, evidence, reports, and audit logs.
- Manager Dashboard: read-only management view focused on risk exposure,
  high-risk departments, mitigation progress, compliance health, and controls
  needing review.
- Risk Analyst Dashboard: scoped view of assigned risks and mitigation plans
  owned by the analyst.
- Control Owner Dashboard: scoped view of assigned controls, mitigation plans,
  compliance items, and related evidence.

## Screenshot Walkthrough

### 1. Login Page

![Login Page](screenshots/01-login-page.png)

The login page provides access to the seeded demo accounts used to review each
role in the application.

### 2. Admin Dashboard

![Admin Dashboard](screenshots/02-admin-dashboard.png)

The Admin dashboard shows a global GRC view with full KPIs and charts across
risks, mitigation plans, compliance, and controls.

### 3. Risk Register

![Risk Register](screenshots/03-risk-register.png)

The risk register lists IT risks with related asset, category, score, level,
owner, status, and due date.

### 4. Risk Details

![Risk Details](screenshots/04-risk-details.png)

The risk detail page connects the risk description, scoring, mapped controls,
mitigation plans, and evidence records.

### 5. Asset Register

![Asset Register](screenshots/05-assets-register.png)

The asset register tracks systems, applications, infrastructure, endpoints, and
cloud services that may carry IT risk.

### 6. Controls Library

![Controls Library](screenshots/06-controls-library.png)

The controls library shows safeguards by category, owner, department, status,
effectiveness, and review date.

### 7. Mitigation Plans

![Mitigation Plans](screenshots/07-mitigation-plans.png)

Mitigation plans track risk follow-up actions, owners, due dates, progress, and
overdue status.

### 8. Compliance Checklist

![Compliance Checklist](screenshots/08-compliance-checklist.png)

The compliance checklist tracks internal requirements, owners, review dates,
statuses, and supporting evidence references.

### 9. Evidence Records

![Evidence Records](screenshots/09-evidence-records.png)

Evidence records provide traceable references linked to risks, controls,
mitigation plans, or compliance items.

### 10. Reports

![Reports](screenshots/10-reports.png)

The reports page provides management-ready report categories with browser views
and Excel export support.

### 11. Audit Logs

![Audit Logs](screenshots/11-audit-logs.png)

The audit log page is Admin-only and records important actions such as database
seeding and report exports.

### 12. Manager Dashboard

![Manager Dashboard](screenshots/12-manager-dashboard.png)

The Manager dashboard is read-only and focuses on management-level risk
exposure, mitigation progress, and compliance health.

### 13. Risk Analyst Dashboard

![Risk Analyst Dashboard](screenshots/13-risk-analyst-dashboard.png)

The Risk Analyst dashboard is scoped to risks and mitigation plans owned by the
signed-in analyst.

### 14. Control Owner Dashboard

![Control Owner Dashboard](screenshots/14-control-owner-dashboard.png)

The Control Owner dashboard is scoped to assigned controls, mitigation plans,
compliance items, and related evidence.

### 15. Access Denied Page

![Access Denied](screenshots/15-access-denied.png)

The 403 page provides a clean response when a user attempts to access a page
outside their role permissions.
