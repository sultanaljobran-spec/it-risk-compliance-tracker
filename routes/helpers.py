from functools import wraps

from flask import abort, flash, redirect, request, session, url_for

from models import ComplianceItem, Control, MitigationPlan, Risk, User, db


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            flash("Please sign in to continue.", "warning")
            return redirect(url_for("auth.login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if not user:
                return redirect(url_for("auth.login", next=request.path))
            if user.role == "Admin" or user.role in roles:
                return view(*args, **kwargs)
            abort(403)

        return wrapped

    return decorator


roles_required = role_required


def is_admin(user):
    return bool(user and user.role == "Admin")


def can_view_page(user, page_name):
    if not user:
        return False
    if is_admin(user):
        return True
    pages = {
        "Manager": {"dashboard", "risks", "reports"},
        "Risk Analyst": {"dashboard", "risks", "assets", "controls", "mitigations", "evidence", "reports"},
        "Control Owner": {"dashboard", "risks", "controls", "mitigations", "compliance", "evidence"},
    }
    return page_name in pages.get(user.role, set())


def can_create_asset(user):
    return bool(user and user.role in {"Admin", "Risk Analyst"})


def can_edit_asset(user, asset=None):
    return can_create_asset(user)


def can_delete_asset(user):
    return is_admin(user)


def can_create_risk(user):
    return bool(user and user.role in {"Admin", "Risk Analyst"})


def can_view_risk(user, risk):
    if not user or not risk:
        return False
    if user.role in {"Admin", "Manager", "Risk Analyst"}:
        return True
    if user.role == "Control Owner":
        control_ids = {mapping.control_id for mapping in risk.risk_controls}
        owns_linked_control = Control.query.filter(
            Control.id.in_(control_ids), Control.owner_id == user.id
        ).first() if control_ids else None
        owns_mitigation = MitigationPlan.query.filter_by(risk_id=risk.id, owner_id=user.id).first()
        return bool(owns_linked_control or owns_mitigation)
    return False


def can_edit_risk(user, risk):
    if not user or not risk:
        return False
    return is_admin(user) or (user.role == "Risk Analyst" and risk.owner_id == user.id)


def can_delete_risk(user):
    return is_admin(user)


def can_map_controls(user):
    return bool(user and user.role in {"Admin", "Risk Analyst"})


def can_create_control(user):
    return is_admin(user)


def can_edit_control(user, control):
    if not user or not control:
        return False
    return is_admin(user) or (user.role == "Control Owner" and control.owner_id == user.id)


def can_delete_control(user):
    return is_admin(user)


def can_create_mitigation(user, risk=None):
    if not user:
        return False
    if is_admin(user):
        return True
    if user.role == "Risk Analyst":
        return risk is None or risk.owner_id == user.id
    return False


def can_update_mitigation(user, mitigation_plan):
    if not user or not mitigation_plan:
        return False
    if is_admin(user):
        return True
    if user.role == "Risk Analyst":
        return mitigation_plan.risk.owner_id == user.id
    if user.role == "Control Owner":
        return mitigation_plan.owner_id == user.id
    return False


def can_create_compliance(user):
    return is_admin(user)


def can_update_compliance(user, compliance_item):
    if not user or not compliance_item:
        return False
    return is_admin(user) or (user.role == "Control Owner" and compliance_item.owner_id == user.id)


def can_add_evidence(user, related_type, related_record):
    if not user or not related_record:
        return False
    if is_admin(user):
        return True
    if user.role == "Risk Analyst":
        if related_type == "Risk":
            return related_record.owner_id == user.id
        if related_type == "MitigationPlan":
            return related_record.risk.owner_id == user.id
        return False
    if user.role == "Control Owner":
        if related_type == "Control":
            return related_record.owner_id == user.id
        if related_type == "MitigationPlan":
            return related_record.owner_id == user.id
        if related_type == "ComplianceItem":
            return related_record.owner_id == user.id
    return False


def can_view_reports(user, slug=None):
    if not user:
        return False
    if user.role in {"Admin", "Manager"}:
        return True
    if user.role == "Risk Analyst":
        return slug in {None, "risk-register", "high-risk", "mitigation-plans"}
    return False


def can_view_audit_logs(user):
    return is_admin(user)


def get_related_record(related_type, related_id):
    models = {
        "Risk": Risk,
        "Control": Control,
        "MitigationPlan": MitigationPlan,
        "ComplianceItem": ComplianceItem,
    }
    model = models.get(related_type)
    if not model:
        return None
    return db.session.get(model, related_id)
