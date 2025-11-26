from flask import Blueprint, render_template, request, redirect, flash, url_for

from repositories.manufacturer_repo import get_all_manufacturers, get_manufacturer_by_id
from actions.manufacturers import handle_manufacturer_action

manufacturers_bp = Blueprint("manufacturers", __name__)


@manufacturers_bp.route("/manufacturers", methods=["GET"])
def manufacturers_index():
    manufacturers = get_all_manufacturers()
    # TODO: manufacturers/index.html template
    return render_template("manufacturers/index.html", manufacturers=manufacturers)


@manufacturers_bp.route("/manufacturers/<int:id>", methods=["GET"])
def manufacturers_show(id):
    manufacturer = get_manufacturer_by_id(id)

    if manufacturer is None:
        flash("Manufacturer not found.", "error")
        return redirect(url_for("manufacturers.manufacturers_index"))

    # TODO: manufacturers/detail.html template
    return render_template("manufacturers/detail.html", manufacturer=manufacturer)


@manufacturers_bp.route("/manufacturers/action", methods=["POST"])
def manufacturers_action_handler():
    result = handle_manufacturer_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


