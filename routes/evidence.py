from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import EvidenceRecord, db
from routes.common import log_action, login_required
from routes.helpers import can_add_evidence, can_view_page, current_user, get_related_record


evidence_bp = Blueprint("evidence", __name__, url_prefix="/evidence")


@evidence_bp.route("/")
@login_required
def list_evidence():
    user = current_user()
    if not can_view_page(user, "evidence"):
        abort(403)
    records = EvidenceRecord.query.order_by(EvidenceRecord.created_at.desc()).all()
    if user.role != "Admin":
        records = [
            record for record in records
            if record.added_by == user.id
            or can_add_evidence(user, record.related_type, get_related_record(record.related_type, record.related_id))
        ]
    return render_template("evidence.html", records=records)


@evidence_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_evidence():
    if not can_view_page(current_user(), "evidence"):
        abort(403)
    if request.method == "POST":
        related_type = request.form["related_type"]
        related_record = get_related_record(related_type, int(request.form["related_id"]))
        if not can_add_evidence(current_user(), related_type, related_record):
            abort(403)
        record = EvidenceRecord(
            title=request.form["title"],
            related_type=related_type,
            related_id=int(request.form["related_id"]),
            evidence_type=request.form["evidence_type"],
            reference=request.form["reference"],
            notes=request.form.get("notes"),
            added_by=current_user().id,
        )
        db.session.add(record)
        db.session.flush()
        log_action("Evidence record added", "EvidenceRecord", record.id, record.title)
        db.session.commit()
        flash("Evidence record added.", "success")
        return redirect(url_for("evidence.list_evidence"))
    return render_template("evidence_form.html")
