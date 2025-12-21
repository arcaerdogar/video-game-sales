from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.platform_repo import get_all_platforms, get_platform_by_id, get_platforms_count, get_distinct_generations
from repositories.manufacturer_repo import get_all_manufacturers
from actions.platforms import handle_platform_action

platforms_bp = Blueprint("platforms", __name__)
ITEMS_PER_PAGE = 50


@platforms_bp.route("/platforms", methods=["GET"])
def platforms_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    # Get filter parameters
    manufacturer_id = request.args.get('manufacturer_id', type=int)
    generation = request.args.get('generation', type=int)
    search = request.args.get('search', type=str)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'platform_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_platforms_count(manufacturer_id=manufacturer_id, generation=generation, search=search)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get platforms with filters and sorting
    platforms = get_all_platforms(
        limit=ITEMS_PER_PAGE,
        offset=offset,
        manufacturer_id=manufacturer_id,
        generation=generation,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # Get filter options
    manufacturers = get_all_manufacturers(limit=1000, offset=0)
    generations = get_distinct_generations()
    
    return render_template(
        "platforms/index.html",
        platforms=platforms,
        active_page="platforms",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count,
        manufacturers=manufacturers,
        generations=generations,
        current_filters={
            'manufacturer_id': manufacturer_id,
            'generation': generation,
            'search': search,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
    )


@platforms_bp.route("/platforms/new", methods=["GET"])
def platforms_new():
    manufacturers = get_all_manufacturers(limit=1000, offset=0)
    
    return render_template(
        "platforms/platform_form.html",
        manufacturers=manufacturers,
        active_page="platforms"
    )


@platforms_bp.route("/platforms/<int:id>/edit", methods=["GET"])
def platforms_edit(id):
    platform = get_platform_by_id(id)
    
    if platform is None:
        flash("Platform not found.", "error")
        return redirect(url_for("platforms.platforms_index"))
    
    manufacturers = get_all_manufacturers(limit=1000, offset=0)
    
    return render_template(
        "platforms/platform_edit.html",
        platform=platform,
        manufacturers=manufacturers,
        active_page="platforms"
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


