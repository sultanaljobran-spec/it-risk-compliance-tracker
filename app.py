import click
from flask import Flask, abort, redirect, render_template, url_for

from config import Config
from models import db
from routes.assets import assets_bp
from routes.auth import auth_bp
from routes.compliance import compliance_bp
from routes.controls import controls_bp
from routes.dashboard import dashboard_bp
from routes.evidence import evidence_bp
from routes.mitigations import mitigations_bp
from routes.reports import reports_bp
from routes.risks import risks_bp
from routes import helpers as permissions
from routes.helpers import can_view_audit_logs, current_user, login_required
from models import AuditLog


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(assets_bp)
    app.register_blueprint(risks_bp)
    app.register_blueprint(controls_bp)
    app.register_blueprint(mitigations_bp)
    app.register_blueprint(compliance_bp)
    app.register_blueprint(evidence_bp)
    app.register_blueprint(reports_bp)

    @app.route("/")
    def index():
        return redirect(url_for("dashboard.index"))

    @app.route("/audit-logs/")
    @login_required
    def audit_logs_alias():
        if not can_view_audit_logs(current_user()):
            abort(403)
        logs = AuditLog.query.order_by(AuditLog.created_at.desc()).limit(250).all()
        return render_template("audit_logs.html", logs=logs)

    @app.context_processor
    def inject_user():
        return {"current_user": current_user(), "permissions": permissions}

    @app.cli.command("init-db")
    def init_db():
        """Reset the SQLite database and load demo data."""
        from seed import seed_database

        seed_database(app)
        click.echo("Initialized IT Risk & Compliance Tracker demo database.")

    @app.template_filter("badge")
    def badge(value):
        return str(value or "").lower().replace(" ", "-")

    @app.errorhandler(403)
    def access_denied(error):
        return render_template("errors/403.html"), 403

    return app


app = create_app()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
