from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import ComplianceItem, Department, EvidenceRecord, User, db
from routes.common import log_action, login_required, parse_date
from routes.helpers import can_create_compliance, can_update_compliance, can_view_page, current_user


compliance_bp = Blueprint("compliance", __name__, url_prefix="/compliance")


@compliance_bp.route("/")
@login_required
def list_compliance():
    user = current_user()
    if not can_view_page(user, "compliance"):
        abort(403)
    query = ComplianceItem.query
    if user.role == "Control Owner":
        query = query.filter_by(owner_id=user.id)
    for field in ["category", "status", "department_id", "owner_id"]:
        value = request.args.get(field)
        if value:
            query = query.filter(getattr(ComplianceItem, field) == value)
    return render_template(
        "compliance.html",
        items=query.order_by(ComplianceItem.review_date).all(),
        departments=Department.query.all(),
        users=User.query.all(),
    )


@compliance_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_compliance():
    if not can_create_compliance(current_user()):
        abort(403)
    if request.method == "POST":
        item = ComplianceItem(**compliance_form())
        db.session.add(item)
        db.session.flush()
        log_action("Compliance item created", "ComplianceItem", item.id)
        db.session.commit()
        flash("Compliance item created.", "success")
        return redirect(url_for("compliance.compliance_detail", item_id=item.id))
    return compliance_form_page()


@compliance_bp.route("/<int:item_id>")
@login_required
def compliance_detail(item_id):
    item = ComplianceItem.query.get_or_404(item_id)
    user = current_user()
    if not can_view_page(user, "compliance"):
        abort(403)
    if user.role == "Control Owner" and item.owner_id != user.id:
        abort(403)
    evidence = EvidenceRecord.query.filter_by(related_type="ComplianceItem", related_id=item.id).all()
    return render_template("compliance_detail.html", item=item, evidence=evidence)


@compliance_bp.route("/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def edit_compliance(item_id):
    item = ComplianceItem.query.get_or_404(item_id)
    if not can_update_compliance(current_user(), item):
        abort(403)
    old_status = item.status
    if request.method == "POST":
        for key, value in compliance_form().items():
            setattr(item, key, value)
        log_action(
            "Compliance status changed" if old_status != item.status else "Compliance item updated",
            "ComplianceItem",
            item.id,
            item.requirement,
        )
        db.session.commit()
        flash("Compliance item updated.", "success")
        return redirect(url_for("compliance.compliance_detail", item_id=item.id))
    return compliance_form_page(item)


def compliance_form_page(item=None):
    return render_template("compliance_form.html", item=item, departments=Department.query.all(), users=User.query.all())


def compliance_form():
    return {
        "requirement": request.form["requirement"],
        "category": request.form["category"],
        "department_id": int(request.form["department_id"]),
        "owner_id": int(request.form["owner_id"]),
        "status": request.form["status"],
        "evidence_reference": request.form.get("evidence_reference"),
        "review_date": parse_date(request.form.get("review_date")),
        "notes": request.form.get("notes"),
    }
