from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from sqlalchemy import or_

from models import Asset, Control, Department, EvidenceRecord, MitigationPlan, Risk, RiskControl, User, db
from routes.common import log_action, login_required, parse_date
from routes.helpers import (
    can_create_risk,
    can_delete_risk,
    can_edit_risk,
    can_map_controls,
    can_view_page,
    can_view_risk,
    current_user,
)


risks_bp = Blueprint("risks", __name__, url_prefix="/risks")


@risks_bp.route("/")
@login_required
def list_risks():
    user = current_user()
    if not can_view_page(user, "risks"):
        abort(403)
    query = Risk.query
    if user.role == "Risk Analyst":
        query = query.filter(Risk.owner_id == user.id)
    elif user.role == "Control Owner":
        owned_control_ids = [control.id for control in Control.query.filter_by(owner_id=user.id).all()]
        owned_mitigation_risk_ids = [
            plan.risk_id for plan in MitigationPlan.query.filter_by(owner_id=user.id).all()
        ]
        mapped_risk_ids = [
            mapping.risk_id for mapping in RiskControl.query.filter(RiskControl.control_id.in_(owned_control_ids)).all()
        ] if owned_control_ids else []
        allowed_ids = set(owned_mitigation_risk_ids + mapped_risk_ids)
        query = query.filter(Risk.id.in_(allowed_ids)) if allowed_ids else query.filter(Risk.id == -1)
    search = request.args.get("q", "").strip()
    if search:
        query = query.filter(or_(Risk.title.contains(search), Risk.description.contains(search)))
    for field in ["risk_level", "category", "status", "department_id", "owner_id"]:
        value = request.args.get(field)
        if value:
            query = query.filter(getattr(Risk, field) == value)
    return render_template(
        "risks.html",
        risks=query.order_by(Risk.risk_score.desc()).all(),
        departments=Department.query.all(),
        users=User.query.all(),
    )


@risks_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_risk():
    if not can_create_risk(current_user()):
        abort(403)
    if request.method == "POST":
        risk = Risk(**risk_form())
        if current_user().role == "Risk Analyst":
            risk.owner_id = current_user().id
        risk.recalculate_score()
        db.session.add(risk)
        db.session.flush()
        log_action("Risk created", "Risk", risk.id, risk.title)
        db.session.commit()
        flash("Risk created.", "success")
        return redirect(url_for("risks.risk_detail", risk_id=risk.id))
    return risk_form_page()


@risks_bp.route("/<int:risk_id>")
@login_required
def risk_detail(risk_id):
    risk = Risk.query.get_or_404(risk_id)
    if not can_view_risk(current_user(), risk):
        abort(403)
    evidence = EvidenceRecord.query.filter_by(related_type="Risk", related_id=risk.id).all()
    mapped_ids = [mapping.control_id for mapping in risk.risk_controls]
    controls = Control.query.filter(~Control.id.in_(mapped_ids)).all() if mapped_ids else Control.query.all()
    return render_template("risk_detail.html", risk=risk, evidence=evidence, controls=controls)


@risks_bp.route("/<int:risk_id>/edit", methods=["GET", "POST"])
@login_required
def edit_risk(risk_id):
    risk = Risk.query.get_or_404(risk_id)
    if not can_edit_risk(current_user(), risk):
        abort(403)
    old_status = risk.status
    if request.method == "POST":
        for key, value in risk_form().items():
            setattr(risk, key, value)
        if current_user().role == "Risk Analyst":
            risk.owner_id = current_user().id
        risk.recalculate_score()
        log_action("Risk status changed" if old_status != risk.status else "Risk updated", "Risk", risk.id, risk.title)
        db.session.commit()
        flash("Risk updated.", "success")
        return redirect(url_for("risks.risk_detail", risk_id=risk.id))
    return risk_form_page(risk)


@risks_bp.route("/<int:risk_id>/delete", methods=["POST"])
@login_required
def delete_risk(risk_id):
    if not can_delete_risk(current_user()):
        abort(403)
    risk = Risk.query.get_or_404(risk_id)
    db.session.delete(risk)
    log_action("Risk deleted", "Risk", risk_id, risk.title)
    db.session.commit()
    flash("Risk deleted.", "info")
    return redirect(url_for("risks.list_risks"))


@risks_bp.route("/<int:risk_id>/controls", methods=["POST"])
@login_required
def add_control_mapping(risk_id):
    if not can_map_controls(current_user()):
        abort(403)
    control_id = int(request.form["control_id"])
    exists = RiskControl.query.filter_by(risk_id=risk_id, control_id=control_id).first()
    if not exists:
        db.session.add(RiskControl(risk_id=risk_id, control_id=control_id))
        log_action("Risk-control mapping added", "Risk", risk_id, f"Control {control_id}")
        db.session.commit()
        flash("Control mapped to risk.", "success")
    return redirect(url_for("risks.risk_detail", risk_id=risk_id))


@risks_bp.route("/<int:risk_id>/controls/<int:mapping_id>/remove", methods=["POST"])
@login_required
def remove_control_mapping(risk_id, mapping_id):
    if not can_map_controls(current_user()):
        abort(403)
    mapping = RiskControl.query.get_or_404(mapping_id)
    db.session.delete(mapping)
    log_action("Risk-control mapping removed", "Risk", risk_id)
    db.session.commit()
    flash("Control mapping removed.", "info")
    return redirect(url_for("risks.risk_detail", risk_id=risk_id))


def risk_form_page(risk=None):
    return render_template(
        "risk_form.html",
        risk=risk,
        assets=Asset.query.all(),
        departments=Department.query.all(),
        users=User.query.all(),
    )


def risk_form():
    return {
        "title": request.form["title"],
        "description": request.form["description"],
        "asset_id": int(request.form["asset_id"]),
        "department_id": int(request.form["department_id"]),
        "category": request.form["category"],
        "impact": int(request.form["impact"]),
        "likelihood": int(request.form["likelihood"]),
        "owner_id": int(request.form["owner_id"]),
        "status": request.form["status"],
        "due_date": parse_date(request.form.get("due_date")),
    }
