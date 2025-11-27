from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.platform_repo import get_all_platforms, get_platform_by_id, get_platforms_count
from actions.platforms import handle_platform_action

platforms_bp = Blueprint("platforms", __name__)
ITEMS_PER_PAGE = 50


@platforms_bp.route("/platforms", methods=["GET"])
def platforms_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    total_count = get_platforms_count()
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE)
    offset = (page - 1) * ITEMS_PER_PAGE
    
    platforms = get_all_platforms(limit=ITEMS_PER_PAGE, offset=offset)
    return render_template(
        "platforms/index.html",
        platforms=platforms,
        active_page="platforms",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count
    )


@platforms_bp.route("/platforms/<int:id>", methods=["GET"])
def platforms_show(id):
    platform = get_platform_by_id(id)

    if platform is None:
        flash("Platform not found.", "error")
        return redirect(url_for("platforms.platforms_index"))

    return render_template("platforms/detail.html", platform=platform, active_page="platforms")


@platforms_bp.route("/platforms/action", methods=["POST"])
def platforms_action_handler():
    result = handle_platform_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


