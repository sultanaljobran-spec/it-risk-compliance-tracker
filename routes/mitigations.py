from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import EvidenceRecord, MitigationPlan, Risk, User, db
from routes.common import log_action, login_required, parse_date
from routes.helpers import can_create_mitigation, can_update_mitigation, can_view_page, current_user


mitigations_bp = Blueprint("mitigations", __name__, url_prefix="/mitigations")


@mitigations_bp.route("/")
@login_required
def list_mitigations():
    user = current_user()
    if not can_view_page(user, "mitigations"):
        abort(403)
    query = MitigationPlan.query
    if user.role == "Risk Analyst":
        query = query.join(Risk).filter(Risk.owner_id == user.id)
    elif user.role == "Control Owner":
        query = query.filter(MitigationPlan.owner_id == user.id)
    if request.args.get("status"):
        query = query.filter_by(status=request.args["status"])
    if request.args.get("owner_id"):
        query = query.filter_by(owner_id=request.args["owner_id"])
    if request.args.get("risk_id"):
        query = query.filter_by(risk_id=request.args["risk_id"])
    plans = query.order_by(MitigationPlan.due_date).all()
    return render_template("mitigations.html", plans=plans, users=User.query.all(), risks=Risk.query.all())


@mitigations_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_mitigation():
    if not can_create_mitigation(current_user()):
        abort(403)
    if request.method == "POST":
        risk = db.session.get(Risk, int(request.form["risk_id"]))
        if not can_create_mitigation(current_user(), risk):
            abort(403)
        plan = MitigationPlan(**mitigation_form())
        db.session.add(plan)
        db.session.flush()
        log_action("Mitigation plan created", "MitigationPlan", plan.id)
        db.session.commit()
        flash("Mitigation plan created.", "success")
        return redirect(url_for("mitigations.mitigation_detail", plan_id=plan.id))
    return mitigation_form_page()


@mitigations_bp.route("/<int:plan_id>")
@login_required
def mitigation_detail(plan_id):
    plan = MitigationPlan.query.get_or_404(plan_id)
    user = current_user()
    if not can_view_page(user, "mitigations") and user.role != "Manager":
        abort(403)
    if user.role == "Control Owner" and plan.owner_id != user.id:
        abort(403)
    evidence = EvidenceRecord.query.filter_by(related_type="MitigationPlan", related_id=plan.id).all()
    return render_template("mitigation_detail.html", plan=plan, evidence=evidence)


@mitigations_bp.route("/<int:plan_id>/edit", methods=["GET", "POST"])
@login_required
def edit_mitigation(plan_id):
    plan = MitigationPlan.query.get_or_404(plan_id)
    if not can_update_mitigation(current_user(), plan):
        abort(403)
    if request.method == "POST":
        updates = mitigation_form()
        user = current_user()
        if user.role == "Control Owner":
            updates = {
                "status": updates["status"],
                "progress_percentage": updates["progress_percentage"],
                "notes": updates["notes"],
            }
        elif user.role == "Risk Analyst":
            new_risk = db.session.get(Risk, updates["risk_id"])
            if not can_create_mitigation(user, new_risk):
                abort(403)
        for key, value in updates.items():
            setattr(plan, key, value)
        log_action("Mitigation plan updated", "MitigationPlan", plan.id)
        db.session.commit()
        flash("Mitigation plan updated.", "success")
        return redirect(url_for("mitigations.mitigation_detail", plan_id=plan.id))
    return mitigation_form_page(plan)


def mitigation_form_page(plan=None):
    user = current_user()
    risks = Risk.query.all()
    if user.role == "Risk Analyst":
        risks = Risk.query.filter_by(owner_id=user.id).all()
    return render_template("mitigation_form.html", plan=plan, risks=risks, users=User.query.all())


def mitigation_form():
    return {
        "risk_id": int(request.form["risk_id"]),
        "action_plan": request.form["action_plan"],
        "owner_id": int(request.form["owner_id"]),
        "due_date": parse_date(request.form["due_date"]),
        "status": request.form["status"],
        "progress_percentage": int(request.form.get("progress_percentage") or 0),
        "notes": request.form.get("notes"),
    }
