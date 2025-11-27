from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.regions_repo import get_all_regions, get_region_by_id, get_regions_count, get_distinct_continents
from actions.regions import handle_region_action

regions_bp = Blueprint("regions", __name__)
ITEMS_PER_PAGE = 50


@regions_bp.route("/regions", methods=["GET"])
def regions_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    # Get filter parameters
    continent = request.args.get('continent', type=str)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'region_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_regions_count(continent=continent)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get regions with filters and sorting
    regions = get_all_regions(
        limit=ITEMS_PER_PAGE,
        offset=offset,
        continent=continent,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # Get filter options
    continents = get_distinct_continents()
    
    return render_template(
        "regions/index.html",
        regions=regions,
        active_page="regions",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count,
        continents=continents,
        current_filters={
            'continent': continent,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
    )


@regions_bp.route("/regions/new", methods=["GET"])
def regions_new():
    return render_template(
        "regions/region_form.html",
        active_page="regions"
    )


@regions_bp.route("/regions/<int:id>/edit", methods=["GET"])
def regions_edit(id):
    region = get_region_by_id(id)
    
    if region is None:
        flash("Region not found.", "error")
        return redirect(url_for("regions.regions_index"))
    
    return render_template(
        "regions/region_edit.html",
        region=region,
        active_page="regions"
    )


@regions_bp.route("/regions/<int:id>", methods=["GET"])
def regions_show(id):
    region = get_region_by_id(id)

    if region is None:
        flash("Region not found.", "error")
        return redirect(url_for("regions.regions_index"))

    return render_template("regions/detail.html", region=region, active_page="regions")


@regions_bp.route("/regions/action", methods=["POST"])
def regions_action_handler():
    result = handle_region_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


