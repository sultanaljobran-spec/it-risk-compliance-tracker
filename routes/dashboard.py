from collections import Counter

from flask import Blueprint, render_template

from models import ComplianceItem, Control, EvidenceRecord, MitigationPlan, Risk
from routes.common import current_user, login_required


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")

RISK_LEVELS = ["Low", "Medium", "High", "Critical"]
MITIGATION_STATUSES = ["Not Started", "In Progress", "Completed", "Overdue"]
COMPLIANCE_STATUSES = ["Compliant", "Partially Compliant", "Non-Compliant", "Not Reviewed"]
CONTROL_EFFECTIVENESS = ["Strong", "Moderate", "Weak", "Not Tested"]
CONTROL_STATUSES = ["Active", "Needs Review", "Ineffective", "Retired"]


@dashboard_bp.route("/")
@login_required
def index():
    user = current_user()
    risks = scoped_risks(user)
    mitigations = scoped_mitigations(user)
    compliance = scoped_compliance(user)
    controls = scoped_controls(user)

    completed_compliance = len([item for item in compliance if item.status == "Compliant"])
    completion_pct = round((completed_compliance / len(compliance)) * 100) if compliance else 0
    high_critical = len([risk for risk in risks if risk.risk_level in ["High", "Critical"]])

    base_kpis = {
        "total_risks": len(risks),
        "high_risks": len([risk for risk in risks if risk.risk_level == "High"]),
        "critical_risks": len([risk for risk in risks if risk.risk_level == "Critical"]),
        "high_critical_risks": high_critical,
        "open_assigned_risks": len([risk for risk in risks if risk.status != "Closed"]),
        "total_mitigations": len(mitigations),
        "open_mitigations": len([plan for plan in mitigations if plan.status != "Completed"]),
        "overdue_mitigations": len([plan for plan in mitigations if plan.is_overdue]),
        "compliance_completion": completion_pct,
        "controls_review": len([control for control in controls if control.status == "Needs Review"]),
        "assigned_controls": len(controls),
        "assigned_compliance": len(compliance),
        "compliance_updates": len([item for item in compliance if item.status != "Compliant"]),
        "evidence_records": scoped_evidence_count(user, controls, mitigations, compliance),
    }

    profile = dashboard_profile(user)
    charts = dashboard_charts(user, risks, mitigations, compliance, controls)
    return render_template("dashboard.html", user=user, profile=profile, kpis=base_kpis, charts=charts)


def dashboard_profile(user):
    profiles = {
        "Admin": {
            "title": "Admin Dashboard",
            "subtitle": "Global GRC view - enterprise risk, controls, mitigation, compliance, and audit visibility.",
            "cards": [
                ("Total Risks", "total_risks", ""),
                ("High Risks", "high_risks", ""),
                ("Critical Risks", "critical_risks", ""),
                ("Open Mitigation Plans", "open_mitigations", ""),
                ("Overdue Mitigation Plans", "overdue_mitigations", ""),
                ("Compliance Completion %", "compliance_completion", "%"),
                ("Controls Needing Review", "controls_review", ""),
            ],
        },
        "Manager": {
            "title": "Manager Dashboard",
            "subtitle": "Management view - high-risk exposure, mitigation progress, and compliance health.",
            "cards": [
                ("Total Risks", "total_risks", ""),
                ("High/Critical Risks", "high_critical_risks", ""),
                ("Overdue Mitigation Plans", "overdue_mitigations", ""),
                ("Compliance Completion %", "compliance_completion", "%"),
                ("Controls Needing Review", "controls_review", ""),
            ],
        },
        "Risk Analyst": {
            "title": "Risk Analyst Dashboard",
            "subtitle": "Assigned risk view - risks, mitigation plans, and follow-up actions owned by you.",
            "cards": [
                ("Assigned Risks", "total_risks", ""),
                ("Open Assigned Risks", "open_assigned_risks", ""),
                ("High/Critical Assigned Risks", "high_critical_risks", ""),
                ("Owned Mitigation Plans", "total_mitigations", ""),
                ("Overdue Owned Mitigation Plans", "overdue_mitigations", ""),
            ],
        },
        "Control Owner": {
            "title": "Control Owner Dashboard",
            "subtitle": "Assigned control view - controls, mitigation progress, compliance updates, and evidence follow-up.",
            "cards": [
                ("Assigned Controls", "assigned_controls", ""),
                ("Controls Needing Review", "controls_review", ""),
                ("Assigned Mitigation Plans", "total_mitigations", ""),
                ("Assigned Compliance Items", "assigned_compliance", ""),
                ("Compliance Items Requiring Update", "compliance_updates", ""),
                ("Related Evidence Records", "evidence_records", ""),
            ],
        },
    }
    profile = profiles.get(user.role, profiles["Manager"])
    if user.role == "Risk Analyst":
        profile = dict(profile)
        profile["cards"] = list(profile["cards"])
    return profile


def scoped_risks(user):
    if user.role == "Risk Analyst":
        return Risk.query.filter_by(owner_id=user.id).all()
    return Risk.query.all()


def scoped_controls(user):
    if user.role == "Control Owner":
        return Control.query.filter_by(owner_id=user.id).all()
    return Control.query.all()


def scoped_mitigations(user):
    if user.role == "Risk Analyst":
        return MitigationPlan.query.join(Risk).filter(Risk.owner_id == user.id).all()
    if user.role == "Control Owner":
        return MitigationPlan.query.filter_by(owner_id=user.id).all()
    return MitigationPlan.query.all()


def scoped_compliance(user):
    if user.role == "Control Owner":
        return ComplianceItem.query.filter_by(owner_id=user.id).all()
    return ComplianceItem.query.all()


def scoped_evidence_count(user, controls, mitigations, compliance):
    if user.role != "Control Owner":
        return EvidenceRecord.query.count()
    related = 0
    control_ids = {control.id for control in controls}
    mitigation_ids = {plan.id for plan in mitigations}
    compliance_ids = {item.id for item in compliance}
    for record in EvidenceRecord.query.all():
        if record.added_by == user.id:
            related += 1
        elif record.related_type == "Control" and record.related_id in control_ids:
            related += 1
        elif record.related_type == "MitigationPlan" and record.related_id in mitigation_ids:
            related += 1
        elif record.related_type == "ComplianceItem" and record.related_id in compliance_ids:
            related += 1
    return related


def dashboard_charts(user, risks, mitigations, compliance, controls):
    if user.role == "Manager":
        high_risks = [risk for risk in risks if risk.risk_level in ["High", "Critical"]]
        review_controls = [control for control in controls if control.status == "Needs Review"]
        return [
            chart("risk_exposure_by_level", "Risk Exposure by Level", count_known(risks, "risk_level", RISK_LEVELS), "No risk exposure data available."),
            chart("high_risk_by_department", "High-Risk Areas by Department", count_values(risk.department.name for risk in high_risks), "No high-risk department data available."),
            chart("mitigation_progress", "Mitigation Progress", count_mitigation_statuses(mitigations), "No mitigation progress data available.", "bar", "Mitigation Plans"),
            chart("compliance_health", "Compliance Health", count_known(compliance, "status", COMPLIANCE_STATUSES), "No compliance status data available.", "bar", "Compliance Items"),
            chart("controls_review_status", "Controls Review Status", count_values(control.department.name for control in review_controls), "No controls needing review data available.", "bar", "Controls"),
        ]
    if user.role == "Risk Analyst":
        return [
            chart("assigned_risks_by_level", "Assigned Risks by Level", count_known(risks, "risk_level", RISK_LEVELS), "No assigned risk data available."),
            chart("assigned_risks_by_category", "Assigned Risks by Category", count_values(risk.category for risk in risks), "No assigned risk category data available."),
            chart("assigned_risks_by_department", "Assigned Risks by Department", count_values(risk.department.name for risk in risks), "No assigned risk department data available."),
            chart("owned_mitigation_plans_by_status", "Owned Mitigation Plans by Status", count_mitigation_statuses(mitigations), "No owned mitigation plan data available.", "bar", "Mitigation Plans"),
        ]
    if user.role == "Control Owner":
        evidence = scoped_evidence_records(user, controls, mitigations, compliance)
        return [
            chart("assigned_controls_by_effectiveness", "Assigned Controls by Effectiveness", count_known(controls, "effectiveness", CONTROL_EFFECTIVENESS), "No assigned control data available.", "bar", "Controls"),
            chart("assigned_controls_by_status", "Assigned Controls by Status", count_known(controls, "status", CONTROL_STATUSES), "No assigned control data available.", "bar", "Controls"),
            chart("assigned_mitigation_plans_by_status", "Assigned Mitigation Plans by Status", count_mitigation_statuses(mitigations), "No assigned mitigation plan data available.", "bar", "Mitigation Plans"),
            chart("assigned_compliance_items_by_status", "Assigned Compliance Items by Status", count_known(compliance, "status", COMPLIANCE_STATUSES), "No assigned compliance items available.", "bar", "Compliance Items"),
            chart("related_evidence_by_type", "Related Evidence by Type", count_values(record.evidence_type for record in evidence), "No related evidence data available.", "doughnut", "Evidence Records"),
        ]
    return [
        chart("risks_by_level", "Risks by Level", count_known(risks, "risk_level", RISK_LEVELS), "No risk data available."),
        chart("risks_by_category", "Risks by Category", count_values(risk.category for risk in risks), "No risk category data available."),
        chart("risks_by_department", "Risks by Department", count_values(risk.department.name for risk in risks), "No risk department data available."),
        chart("mitigation_plans_by_status", "Mitigation Plans by Status", count_mitigation_statuses(mitigations), "No mitigation plan data available.", "bar", "Mitigation Plans"),
        chart("compliance_status_overview", "Compliance Status Overview", count_known(compliance, "status", COMPLIANCE_STATUSES), "No compliance status data available.", "bar", "Compliance Items"),
        chart("controls_by_effectiveness", "Controls by Effectiveness", count_known(controls, "effectiveness", CONTROL_EFFECTIVENESS), "No control effectiveness data available.", "bar", "Controls"),
    ]


def chart(chart_id, title, data, empty_message, chart_type="doughnut", dataset_label="Count"):
    return {
        "id": chart_id,
        "title": title,
        "data": data,
        "empty_message": empty_message,
        "type": chart_type,
        "dataset_label": dataset_label,
        "show_legend": chart_type != "bar",
    }


def count_values(values):
    counts = Counter(value for value in values if value)
    return {label: count for label, count in counts.items() if count}


def count_known(records, attr, allowed_labels):
    counts = Counter(getattr(record, attr, None) for record in records)
    return {label: counts[label] for label in allowed_labels if counts[label]}


def count_mitigation_statuses(mitigations):
    counts = Counter("Overdue" if plan.is_overdue else plan.status for plan in mitigations)
    return {label: counts[label] for label in MITIGATION_STATUSES if counts[label]}


def scoped_evidence_records(user, controls, mitigations, compliance):
    if user.role != "Control Owner":
        return EvidenceRecord.query.all()
    records = []
    control_ids = {control.id for control in controls}
    mitigation_ids = {plan.id for plan in mitigations}
    compliance_ids = {item.id for item in compliance}
    for record in EvidenceRecord.query.all():
        if record.added_by == user.id:
            records.append(record)
        elif record.related_type == "Control" and record.related_id in control_ids:
            records.append(record)
        elif record.related_type == "MitigationPlan" and record.related_id in mitigation_ids:
            records.append(record)
        elif record.related_type == "ComplianceItem" and record.related_id in compliance_ids:
            records.append(record)
    return records
