from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.manufacturer_repo import get_all_manufacturers, get_manufacturer_by_id, get_manufacturers_count
from repositories.regions_repo import get_all_regions
from actions.manufacturers import handle_manufacturer_action

manufacturers_bp = Blueprint("manufacturers", __name__)
ITEMS_PER_PAGE = 50


@manufacturers_bp.route("/manufacturers", methods=["GET"])
def manufacturers_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    # Get filter parameters
    headquarters_region_id = request.args.get('headquarters_region_id', type=int)
    search = request.args.get('search', type=str)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'manufacturer_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_manufacturers_count(headquarters_region_id=headquarters_region_id, search=search)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get manufacturers with filters and sorting
    manufacturers = get_all_manufacturers(
        limit=ITEMS_PER_PAGE,
        offset=offset,
        headquarters_region_id=headquarters_region_id,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # Get filter options
    regions = get_all_regions(limit=1000, offset=0)
    
    return render_template(
        "manufacturers/index.html",
        manufacturers=manufacturers,
        active_page="manufacturers",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count,
        regions=regions,
        current_filters={
            'headquarters_region_id': headquarters_region_id,
            'search': search,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
    )


@manufacturers_bp.route("/manufacturers/new", methods=["GET"])
def manufacturers_new():
    regions = get_all_regions(limit=1000, offset=0)
    
    return render_template(
        "manufacturers/manufacturer_form.html",
        regions=regions,
        active_page="manufacturers"
    )


@manufacturers_bp.route("/manufacturers/<int:id>/edit", methods=["GET"])
def manufacturers_edit(id):
    manufacturer = get_manufacturer_by_id(id)
    
    if manufacturer is None:
        flash("Manufacturer not found.", "error")
        return redirect(url_for("manufacturers.manufacturers_index"))
    
    regions = get_all_regions(limit=1000, offset=0)
    
    return render_template(
        "manufacturers/manufacturer_edit.html",
        manufacturer=manufacturer,
        regions=regions,
        active_page="manufacturers"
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


