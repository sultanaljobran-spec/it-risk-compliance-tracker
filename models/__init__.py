from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash


db = SQLAlchemy()


def utc_now():
    return datetime.now(timezone.utc)


class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.Text)

    users = db.relationship("User", back_populates="department")
    assets = db.relationship("Asset", back_populates="department")
    risks = db.relationship("Risk", back_populates="department")
    controls = db.relationship("Control", back_populates="department")
    compliance_items = db.relationship("ComplianceItem", back_populates="department")


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"))
    is_active = db.Column(db.Boolean, default=True)

    department = db.relationship("Department", back_populates="users")
    owned_risks = db.relationship("Risk", back_populates="owner")
    owned_controls = db.relationship("Control", back_populates="owner")
    mitigation_plans = db.relationship("MitigationPlan", back_populates="owner")
    compliance_items = db.relationship("ComplianceItem", back_populates="owner")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Asset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    asset_name = db.Column(db.String(160), nullable=False)
    asset_type = db.Column(db.String(80), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"), nullable=False)
    owner = db.Column(db.String(120), nullable=False)
    criticality = db.Column(db.String(30), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Active")
    description = db.Column(db.Text)

    department = db.relationship("Department", back_populates="assets")
    risks = db.relationship("Risk", back_populates="asset", cascade="all, delete-orphan")


class Risk(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    asset_id = db.Column(db.Integer, db.ForeignKey("asset.id"), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    impact = db.Column(db.Integer, nullable=False)
    likelihood = db.Column(db.Integer, nullable=False)
    risk_score = db.Column(db.Integer, nullable=False)
    risk_level = db.Column(db.String(30), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Open")
    due_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=utc_now)
    updated_at = db.Column(db.DateTime, default=utc_now, onupdate=utc_now)

    asset = db.relationship("Asset", back_populates="risks")
    department = db.relationship("Department", back_populates="risks")
    owner = db.relationship("User", back_populates="owned_risks")
    risk_controls = db.relationship("RiskControl", back_populates="risk", cascade="all, delete-orphan")
    mitigation_plans = db.relationship("MitigationPlan", back_populates="risk", cascade="all, delete-orphan")

    def recalculate_score(self):
        self.risk_score = self.impact * self.likelihood
        self.risk_level = risk_level_for_score(self.risk_score)


class Control(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    control_name = db.Column(db.String(180), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Active")
    effectiveness = db.Column(db.String(50), nullable=False, default="Not Tested")
    review_date = db.Column(db.Date)

    owner = db.relationship("User", back_populates="owned_controls")
    department = db.relationship("Department", back_populates="controls")
    risk_controls = db.relationship("RiskControl", back_populates="control", cascade="all, delete-orphan")


class RiskControl(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    risk_id = db.Column(db.Integer, db.ForeignKey("risk.id"), nullable=False)
    control_id = db.Column(db.Integer, db.ForeignKey("control.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)

    risk = db.relationship("Risk", back_populates="risk_controls")
    control = db.relationship("Control", back_populates="risk_controls")
    __table_args__ = (db.UniqueConstraint("risk_id", "control_id", name="uq_risk_control"),)


class MitigationPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    risk_id = db.Column(db.Integer, db.ForeignKey("risk.id"), nullable=False)
    action_plan = db.Column(db.Text, nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Not Started")
    progress_percentage = db.Column(db.Integer, default=0)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=utc_now)
    updated_at = db.Column(db.DateTime, default=utc_now, onupdate=utc_now)

    risk = db.relationship("Risk", back_populates="mitigation_plans")
    owner = db.relationship("User", back_populates="mitigation_plans")

    @property
    def is_overdue(self):
        return self.status != "Completed" and self.due_date and self.due_date < utc_now().date()


class ComplianceItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    requirement = db.Column(db.String(240), nullable=False)
    category = db.Column(db.String(80), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Not Reviewed")
    evidence_reference = db.Column(db.String(255))
    review_date = db.Column(db.Date)
    notes = db.Column(db.Text)

    department = db.relationship("Department", back_populates="compliance_items")
    owner = db.relationship("User", back_populates="compliance_items")


class EvidenceRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False)
    related_type = db.Column(db.String(50), nullable=False)
    related_id = db.Column(db.Integer, nullable=False)
    evidence_type = db.Column(db.String(60), nullable=False)
    reference = db.Column(db.String(255), nullable=False)
    notes = db.Column(db.Text)
    added_by = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)

    user = db.relationship("User")


class AuditLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(140), nullable=False)
    entity_type = db.Column(db.String(60), nullable=False)
    entity_id = db.Column(db.Integer)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    details = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=utc_now)

    user = db.relationship("User")


def risk_level_for_score(score):
    if score <= 5:
        return "Low"
    if score <= 10:
        return "Medium"
    if score <= 15:
        return "High"
    return "Critical"
