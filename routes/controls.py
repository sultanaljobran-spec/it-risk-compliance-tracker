from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import Control, Department, EvidenceRecord, User, db
from routes.common import log_action, login_required, parse_date
from routes.helpers import (
    can_create_control,
    can_delete_control,
    can_edit_control,
    can_view_page,
    current_user,
)


controls_bp = Blueprint("controls", __name__, url_prefix="/controls")


@controls_bp.route("/")
@login_required
def list_controls():
    user = current_user()
    if not can_view_page(user, "controls"):
        abort(403)
    query = Control.query
    if user.role == "Control Owner":
        query = query.filter_by(owner_id=user.id)
    return render_template("controls.html", controls=query.order_by(Control.control_name).all())


@controls_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_control():
    if not can_create_control(current_user()):
        abort(403)
    if request.method == "POST":
        control = Control(**control_form())
        db.session.add(control)
        db.session.flush()
        log_action("Control created", "Control", control.id, control.control_name)
        db.session.commit()
        flash("Control created.", "success")
        return redirect(url_for("controls.control_detail", control_id=control.id))
    return control_form_page()


@controls_bp.route("/<int:control_id>")
@login_required
def control_detail(control_id):
    user = current_user()
    if not can_view_page(user, "controls"):
        abort(403)
    control = Control.query.get_or_404(control_id)
    if user.role == "Control Owner" and control.owner_id != user.id:
        abort(403)
    evidence = EvidenceRecord.query.filter_by(related_type="Control", related_id=control.id).all()
    return render_template("control_detail.html", control=control, evidence=evidence)


@controls_bp.route("/<int:control_id>/edit", methods=["GET", "POST"])
@login_required
def edit_control(control_id):
    control = Control.query.get_or_404(control_id)
    if not can_edit_control(current_user(), control):
        abort(403)
    if request.method == "POST":
        updates = control_form()
        if current_user().role == "Control Owner":
            updates = {
                "status": updates["status"],
                "effectiveness": updates["effectiveness"],
                "review_date": updates["review_date"],
                "description": updates["description"],
            }
        for key, value in updates.items():
            setattr(control, key, value)
        log_action("Control updated", "Control", control.id, control.control_name)
        db.session.commit()
        flash("Control updated.", "success")
        return redirect(url_for("controls.control_detail", control_id=control.id))
    return control_form_page(control)


@controls_bp.route("/<int:control_id>/delete", methods=["POST"])
@login_required
def delete_control(control_id):
    if not can_delete_control(current_user()):
        abort(403)
    control = Control.query.get_or_404(control_id)
    db.session.delete(control)
    log_action("Control deleted", "Control", control_id, control.control_name)
    db.session.commit()
    flash("Control deleted.", "info")
    return redirect(url_for("controls.list_controls"))


def control_form_page(control=None):
    return render_template("control_form.html", control=control, departments=Department.query.all(), users=User.query.all())


def control_form():
    return {
        "control_name": request.form["control_name"],
        "category": request.form["category"],
        "description": request.form["description"],
        "owner_id": int(request.form["owner_id"]),
        "department_id": int(request.form["department_id"]),
        "status": request.form["status"],
        "effectiveness": request.form["effectiveness"],
        "review_date": parse_date(request.form.get("review_date")),
    }
