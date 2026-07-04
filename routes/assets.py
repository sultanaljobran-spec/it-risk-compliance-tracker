from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import Asset, Department, db
from routes.common import log_action, login_required
from routes.helpers import can_create_asset, can_delete_asset, can_edit_asset, can_view_page, current_user


assets_bp = Blueprint("assets", __name__, url_prefix="/assets")


@assets_bp.route("/")
@login_required
def list_assets():
    if not can_view_page(current_user(), "assets"):
        abort(403)
    return render_template("assets.html", assets=Asset.query.order_by(Asset.asset_name).all())


@assets_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_asset():
    if not can_create_asset(current_user()):
        abort(403)
    if request.method == "POST":
        asset = Asset(**asset_form())
        db.session.add(asset)
        log_action("Asset created", "Asset", details=asset.asset_name)
        db.session.commit()
        flash("Asset created.", "success")
        return redirect(url_for("assets.list_assets"))
    return render_template("asset_form.html", asset=None, departments=Department.query.all())


@assets_bp.route("/<int:asset_id>")
@login_required
def asset_detail(asset_id):
    if not can_view_page(current_user(), "assets"):
        abort(403)
    return render_template("asset_detail.html", asset=Asset.query.get_or_404(asset_id))


@assets_bp.route("/<int:asset_id>/edit", methods=["GET", "POST"])
@login_required
def edit_asset(asset_id):
    asset = Asset.query.get_or_404(asset_id)
    if not can_edit_asset(current_user(), asset):
        abort(403)
    if request.method == "POST":
        for key, value in asset_form().items():
            setattr(asset, key, value)
        log_action("Asset updated", "Asset", asset.id, asset.asset_name)
        db.session.commit()
        flash("Asset updated.", "success")
        return redirect(url_for("assets.asset_detail", asset_id=asset.id))
    return render_template("asset_form.html", asset=asset, departments=Department.query.all())


@assets_bp.route("/<int:asset_id>/delete", methods=["POST"])
@login_required
def delete_asset(asset_id):
    if not can_delete_asset(current_user()):
        abort(403)
    asset = Asset.query.get_or_404(asset_id)
    db.session.delete(asset)
    log_action("Asset deleted", "Asset", asset_id, asset.asset_name)
    db.session.commit()
    flash("Asset deleted.", "info")
    return redirect(url_for("assets.list_assets"))


def asset_form():
    return {
        "asset_name": request.form["asset_name"],
        "asset_type": request.form["asset_type"],
        "department_id": int(request.form["department_id"]),
        "owner": request.form["owner"],
        "criticality": request.form["criticality"],
        "status": request.form["status"],
        "description": request.form.get("description"),
    }
