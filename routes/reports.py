from io import BytesIO

import pandas as pd
from flask import Blueprint, abort, render_template, send_file

from models import AuditLog, ComplianceItem, Control, MitigationPlan, Risk, db
from routes.common import log_action, login_required
from routes.helpers import can_view_audit_logs, can_view_reports, current_user


reports_bp = Blueprint("reports", __name__, url_prefix="/reports")


REPORTS = {
    "risk-register": "Risk Register Report",
    "high-risk": "High Risk Report",
    "mitigation-plans": "Mitigation Plan Report",
    "compliance-status": "Compliance Status Report",
    "controls-effectiveness": "Controls Effectiveness Report",
}


@reports_bp.route("/")
@login_required
def index():
    user = current_user()
    if not can_view_reports(user):
        abort(403)
    reports = {slug: title for slug, title in REPORTS.items() if can_view_reports(user, slug)}
    return render_template("reports.html", reports=reports)


@reports_bp.route("/<slug>")
@login_required
def view_report(slug):
    if slug not in REPORTS:
        abort(404)
    if not can_view_reports(current_user(), slug):
        abort(403)
    return render_template("report_detail.html", title=REPORTS[slug], slug=slug, rows=report_rows(slug, current_user()))


@reports_bp.route("/<slug>/export")
@login_required
def export_report(slug):
    if slug not in REPORTS:
        abort(404)
    if not can_view_reports(current_user(), slug):
        abort(403)
    rows = report_rows(slug, current_user())
    output = BytesIO()
    pd.DataFrame(rows).to_excel(output, index=False, sheet_name="Report")
    output.seek(0)
    log_action("Report exported", "Report", details=REPORTS[slug])
    db.session.commit()
    return send_file(
        output,
        as_attachment=True,
        download_name=f"{slug}.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


@reports_bp.route("/audit-logs")
@login_required
def audit_logs():
    if not can_view_audit_logs(current_user()):
        abort(403)
    logs = AuditLog.query.order_by(AuditLog.created_at.desc()).limit(250).all()
    return render_template("audit_logs.html", logs=logs)


def report_rows(slug, user):
    risks_query = Risk.query
    mitigations_query = MitigationPlan.query
    if user.role == "Risk Analyst":
        risks_query = risks_query.filter(Risk.owner_id == user.id)
        mitigations_query = mitigations_query.join(Risk).filter(Risk.owner_id == user.id)
    if slug == "risk-register":
        return [
            {
                "Title": risk.title,
                "Asset": risk.asset.asset_name,
                "Department": risk.department.name,
                "Category": risk.category,
                "Score": risk.risk_score,
                "Level": risk.risk_level,
                "Owner": risk.owner.name,
                "Status": risk.status,
                "Due Date": risk.due_date,
            }
            for risk in risks_query.order_by(Risk.risk_score.desc()).all()
        ]
    if slug == "high-risk":
        return [
            {"Title": risk.title, "Level": risk.risk_level, "Score": risk.risk_score, "Owner": risk.owner.name, "Status": risk.status}
            for risk in risks_query.filter(Risk.risk_level.in_(["High", "Critical"])).order_by(Risk.risk_score.desc()).all()
        ]
    if slug == "mitigation-plans":
        return [
            {
                "Risk": plan.risk.title,
                "Action Plan": plan.action_plan,
                "Owner": plan.owner.name,
                "Due Date": plan.due_date,
                "Status": "Overdue" if plan.is_overdue else plan.status,
                "Progress": plan.progress_percentage,
            }
            for plan in mitigations_query.order_by(MitigationPlan.due_date).all()
        ]
    if slug == "compliance-status":
        return [
            {
                "Requirement": item.requirement,
                "Category": item.category,
                "Department": item.department.name,
                "Owner": item.owner.name,
                "Status": item.status,
                "Review Date": item.review_date,
            }
            for item in ComplianceItem.query.order_by(ComplianceItem.review_date).all()
        ]
    return [
        {
            "Control": control.control_name,
            "Category": control.category,
            "Owner": control.owner.name,
            "Department": control.department.name,
            "Status": control.status,
            "Effectiveness": control.effectiveness,
            "Review Date": control.review_date,
        }
        for control in Control.query.order_by(Control.control_name).all()
    ]
