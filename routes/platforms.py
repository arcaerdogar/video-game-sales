from flask import Blueprint, render_template, request, redirect, flash, url_for

from repositories.platform_repo import get_all_platforms, get_platform_by_id
from actions.platforms import handle_platform_action

platforms_bp = Blueprint("platforms", __name__)


@platforms_bp.route("/platforms", methods=["GET"])
def platforms_index():
    platforms = get_all_platforms()
    # TODO: platforms/index.html template
    return render_template("platforms/index.html", platforms=platforms)


@platforms_bp.route("/platforms/<int:id>", methods=["GET"])
def platforms_show(id):
    platform = get_platform_by_id(id)

    if platform is None:
        flash("Platform not found.", "error")
        return redirect(url_for("platforms.platforms_index"))

    # TODO: platforms/detail.html template
    return render_template("platforms/detail.html", platform=platform)


@platforms_bp.route("/platforms/action", methods=["POST"])
def platforms_action_handler():
    result = handle_platform_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


