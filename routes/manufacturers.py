from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.manufacturer_repo import get_all_manufacturers, get_manufacturer_by_id, get_manufacturers_count
from actions.manufacturers import handle_manufacturer_action

manufacturers_bp = Blueprint("manufacturers", __name__)
ITEMS_PER_PAGE = 50


@manufacturers_bp.route("/manufacturers", methods=["GET"])
def manufacturers_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    total_count = get_manufacturers_count()
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE)
    offset = (page - 1) * ITEMS_PER_PAGE
    
    manufacturers = get_all_manufacturers(limit=ITEMS_PER_PAGE, offset=offset)
    return render_template(
        "manufacturers/index.html",
        manufacturers=manufacturers,
        active_page="manufacturers",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count
    )


@manufacturers_bp.route("/manufacturers/<int:id>", methods=["GET"])
def manufacturers_show(id):
    manufacturer = get_manufacturer_by_id(id)

    if manufacturer is None:
        flash("Manufacturer not found.", "error")
        return redirect(url_for("manufacturers.manufacturers_index"))

    return render_template("manufacturers/detail.html", manufacturer=manufacturer, active_page="manufacturers")


@manufacturers_bp.route("/manufacturers/action", methods=["POST"])
def manufacturers_action_handler():
    result = handle_manufacturer_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


