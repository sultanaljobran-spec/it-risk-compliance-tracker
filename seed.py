from datetime import datetime, timedelta, timezone

from app import create_app
from models import (
    Asset,
    AuditLog,
    ComplianceItem,
    Control,
    Department,
    EvidenceRecord,
    MitigationPlan,
    Risk,
    RiskControl,
    User,
    db,
)


def seed_database(app=None):
    app = app or create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        today = datetime.now(timezone.utc).date()

        departments = [
            Department(name="Finance", description="Financial systems and reporting"),
            Department(name="Human Resources", description="People systems and employee records"),
            Department(name="Sales", description="CRM and customer-facing operations"),
            Department(name="IT Operations", description="Infrastructure and endpoint services"),
            Department(name="Security", description="Governance, risk, and security controls"),
        ]
        db.session.add_all(departments)
        db.session.flush()
        dept = {department.name: department for department in departments}

        users = [
            ("Admin User", "admin@example.com", "admin123", "Admin", "Security"),
            ("Risk Analyst", "analyst@example.com", "analyst123", "Risk Analyst", "Security"),
            ("Control Owner", "owner@example.com", "owner123", "Control Owner", "IT Operations"),
            ("IT Manager", "manager@example.com", "manager123", "Manager", "IT Operations"),
        ]
        user_objects = []
        for name, email, password, role, dept_name in users:
            user = User(name=name, email=email, role=role, department=dept[dept_name])
            user.set_password(password)
            user_objects.append(user)
        db.session.add_all(user_objects)
        db.session.flush()
        people = {user.email: user for user in user_objects}

        assets = [
            Asset(asset_name="ERP Finance", asset_type="Business Application", department=dept["Finance"], owner="Finance Systems Lead", criticality="Critical", status="Active", description="Core finance and month-end close platform."),
            Asset(asset_name="HR Self Service", asset_type="Business Application", department=dept["Human Resources"], owner="HRIS Manager", criticality="High", status="Active", description="Employee self-service portal for HR records."),
            Asset(asset_name="Sales CRM", asset_type="Cloud Service", department=dept["Sales"], owner="Sales Operations", criticality="High", status="Active", description="Customer pipeline and account management platform."),
            Asset(asset_name="Application Server VM", asset_type="Server", department=dept["IT Operations"], owner="Infrastructure Team", criticality="High", status="Active", description="Shared virtual server for internal applications."),
            Asset(asset_name="Network Firewall", asset_type="Network Device", department=dept["IT Operations"], owner="Network Team", criticality="Critical", status="Active", description="Perimeter firewall controlling inbound and outbound traffic."),
            Asset(asset_name="Employee Laptop Fleet", asset_type="Endpoint", department=dept["IT Operations"], owner="Endpoint Services", criticality="Medium", status="Active", description="Managed laptop fleet for employees."),
        ]
        db.session.add_all(assets)
        db.session.flush()
        asset = {item.asset_name: item for item in assets}

        analyst = people["analyst@example.com"]
        owner = people["owner@example.com"]
        risks = [
            Risk(title="Unauthorized access to HR Self Service", description="Inactive accounts and weak access reviews could allow inappropriate access to employee records.", asset=asset["HR Self Service"], department=dept["Human Resources"], category="Access Control", impact=5, likelihood=3, owner=analyst, status="Open", due_date=today + timedelta(days=21)),
            Risk(title="Missing backup verification for ERP Finance", description="Backup jobs exist but restore testing is not consistently evidenced.", asset=asset["ERP Finance"], department=dept["Finance"], category="Backup and Recovery", impact=5, likelihood=4, owner=analyst, status="In Progress", due_date=today + timedelta(days=14)),
            Risk(title="Delayed patching on Application Server VM", description="Critical operating system patches are not applied within the agreed maintenance window.", asset=asset["Application Server VM"], department=dept["IT Operations"], category="Change Management", impact=4, likelihood=4, owner=owner, status="Open", due_date=today - timedelta(days=5)),
            Risk(title="Weak logging coverage for Sales CRM", description="Administrative actions are not reviewed regularly and alert coverage is incomplete.", asset=asset["Sales CRM"], department=dept["Sales"], category="Logging and Monitoring", impact=4, likelihood=3, owner=analyst, status="Open", due_date=today + timedelta(days=30)),
            Risk(title="Firewall rule review overdue", description="Legacy firewall rules may permit unnecessary network access.", asset=asset["Network Firewall"], department=dept["IT Operations"], category="Asset Management", impact=4, likelihood=4, owner=owner, status="In Progress", due_date=today - timedelta(days=2)),
            Risk(title="Laptop encryption compliance incomplete", description="A subset of laptop devices lacks current encryption status evidence.", asset=asset["Employee Laptop Fleet"], department=dept["IT Operations"], category="Data Protection", impact=3, likelihood=3, owner=owner, status="Open", due_date=today + timedelta(days=10)),
        ]
        for risk in risks:
            risk.recalculate_score()
        db.session.add_all(risks)
        db.session.flush()

        controls = [
            Control(control_name="Multi-Factor Authentication", category="Technical", description="MFA enforced for privileged and remote access.", owner=owner, department=dept["Security"], status="Active", effectiveness="Strong", review_date=today + timedelta(days=60)),
            Control(control_name="Quarterly Access Review", category="Administrative", description="Managers review user access every quarter.", owner=analyst, department=dept["Security"], status="Needs Review", effectiveness="Moderate", review_date=today - timedelta(days=7)),
            Control(control_name="Backup Verification", category="Corrective", description="Monthly restore test evidence for critical applications.", owner=owner, department=dept["IT Operations"], status="Needs Review", effectiveness="Weak", review_date=today - timedelta(days=3)),
            Control(control_name="Patch Management", category="Preventive", description="Patch cycle with prioritization for critical vulnerabilities.", owner=owner, department=dept["IT Operations"], status="Active", effectiveness="Moderate", review_date=today + timedelta(days=25)),
            Control(control_name="Audit Logging", category="Detective", description="Application logs retained and reviewed for privileged actions.", owner=analyst, department=dept["Security"], status="Active", effectiveness="Moderate", review_date=today + timedelta(days=35)),
            Control(control_name="Firewall Rule Review", category="Technical", description="Periodic review and recertification of firewall rules.", owner=owner, department=dept["IT Operations"], status="Needs Review", effectiveness="Weak", review_date=today - timedelta(days=1)),
            Control(control_name="Endpoint Encryption", category="Technical", description="Full disk encryption monitored for managed endpoints.", owner=owner, department=dept["IT Operations"], status="Active", effectiveness="Moderate", review_date=today + timedelta(days=45)),
        ]
        db.session.add_all(controls)
        db.session.flush()
        control = {item.control_name: item for item in controls}

        mappings = [
            (risks[0], control["Multi-Factor Authentication"]),
            (risks[0], control["Quarterly Access Review"]),
            (risks[1], control["Backup Verification"]),
            (risks[2], control["Patch Management"]),
            (risks[3], control["Audit Logging"]),
            (risks[4], control["Firewall Rule Review"]),
            (risks[5], control["Endpoint Encryption"]),
        ]
        db.session.add_all([RiskControl(risk=risk, control=ctrl) for risk, ctrl in mappings])

        plans = [
            MitigationPlan(risk=risks[0], action_plan="Complete access recertification and disable inactive HR accounts.", owner=analyst, due_date=today + timedelta(days=21), status="In Progress", progress_percentage=45, notes="Owner list received from HR."),
            MitigationPlan(risk=risks[1], action_plan="Run ERP restore test and attach evidence to the compliance record.", owner=owner, due_date=today + timedelta(days=14), status="In Progress", progress_percentage=30, notes="Restore window scheduled."),
            MitigationPlan(risk=risks[2], action_plan="Apply pending patches during emergency maintenance window.", owner=owner, due_date=today - timedelta(days=5), status="In Progress", progress_percentage=70, notes="Two servers remain."),
            MitigationPlan(risk=risks[4], action_plan="Review legacy firewall rules and remove unused access.", owner=owner, due_date=today - timedelta(days=2), status="Not Started", progress_percentage=10, notes="Awaiting network owner approval."),
        ]
        db.session.add_all(plans)

        compliance = [
            ComplianceItem(requirement="Privileged access must be reviewed quarterly.", category="Access Control", department=dept["Security"], owner=owner, status="Partially Compliant", evidence_reference="Access review tracker Q3", review_date=today + timedelta(days=20), notes="HR review pending."),
            ComplianceItem(requirement="Critical systems must have verified backups.", category="Backup and Recovery", department=dept["IT Operations"], owner=owner, status="Non-Compliant", evidence_reference="Backup report BR-104", review_date=today - timedelta(days=4), notes="ERP restore test missing."),
            ComplianceItem(requirement="Firewall rules must be recertified semi-annually.", category="Asset Management", department=dept["IT Operations"], owner=owner, status="Partially Compliant", evidence_reference="Firewall review worksheet", review_date=today - timedelta(days=1), notes="Legacy rules under review."),
            ComplianceItem(requirement="Endpoint encryption must be reported monthly.", category="Data Protection", department=dept["IT Operations"], owner=owner, status="Compliant", evidence_reference="Endpoint compliance dashboard", review_date=today + timedelta(days=28), notes="Exception list opened."),
        ]
        db.session.add_all(compliance)
        db.session.flush()

        db.session.add_all(
            [
                EvidenceRecord(title="HR access review export", related_type="Risk", related_id=risks[0].id, evidence_type="Report", reference="GRC-ACCESS-Q3", notes="Initial review export.", added_by=analyst.id),
                EvidenceRecord(title="Backup job summary", related_type="ComplianceItem", related_id=compliance[1].id, evidence_type="System Record", reference="BackupConsole-ERP-Weekly", notes="Shows job success but no restore evidence.", added_by=owner.id),
                EvidenceRecord(title="Firewall rule review notes", related_type="Control", related_id=control["Firewall Rule Review"].id, evidence_type="Review Note", reference="NET-FW-REVIEW", notes="Rule owners contacted.", added_by=owner.id),
            ]
        )
        db.session.add(AuditLog(action="Database seeded", entity_type="System", details="Initial demo dataset created."))
        db.session.commit()
        print("Database seeded successfully.")


if __name__ == "__main__":
    seed_database()
