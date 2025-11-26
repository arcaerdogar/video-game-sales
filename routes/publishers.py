from flask import Blueprint, render_template, request, redirect, flash, url_for

from repositories.publishers_repo import get_all_publishers, get_publisher_by_id
from actions.publishers import handle_publisher_action

publishers_bp = Blueprint("publishers", __name__)


@publishers_bp.route("/publishers", methods=["GET"])
def publishers_index():
    publishers = get_all_publishers()
    # TODO: publishers/index.html template
    return render_template("publishers/index.html", publishers=publishers)


@publishers_bp.route("/publishers/<int:id>", methods=["GET"])
def publishers_show(id):
    publisher = get_publisher_by_id(id)

    if publisher is None:
        flash("Publisher not found.", "error")
        return redirect(url_for("publishers.publishers_index"))

    # TODO: publishers/detail.html template
    return render_template("publishers/detail.html", publisher=publisher)


@publishers_bp.route("/publishers/action", methods=["POST"])
def publishers_action_handler():
    result = handle_publisher_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


