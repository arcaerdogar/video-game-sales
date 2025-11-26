from flask import Blueprint, render_template, request, redirect, flash, url_for

from repositories.regions_repo import get_all_regions, get_region_by_id
from actions.regions import handle_region_action

regions_bp = Blueprint("regions", __name__)


@regions_bp.route("/regions", methods=["GET"])
def regions_index():
    regions = get_all_regions()
    # TODO: regions/index.html template
    return render_template("regions/index.html", regions=regions)


@regions_bp.route("/regions/<int:id>", methods=["GET"])
def regions_show(id):
    region = get_region_by_id(id)

    if region is None:
        flash("Region not found.", "error")
        return redirect(url_for("regions.regions_index"))

    # TODO: regions/detail.html template
    return render_template("regions/detail.html", region=region)


@regions_bp.route("/regions/action", methods=["POST"])
def regions_action_handler():
    result = handle_region_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


