from datetime import datetime

from models import AuditLog, db
from routes.helpers import current_user, login_required, role_required, roles_required


def log_action(action, entity_type, entity_id=None, details=None):
    user = current_user()
    db.session.add(
        AuditLog(
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            user_id=user.id if user else None,
            details=details,
        )
    )


def parse_date(value):
    if not value:
        return None
    if hasattr(value, "year"):
        return value
    return datetime.strptime(value, "%Y-%m-%d").date()
