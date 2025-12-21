from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.publishers_repo import get_all_publishers, get_publisher_by_id, get_publishers_count
from repositories.regions_repo import get_all_regions
from actions.publishers import handle_publisher_action

publishers_bp = Blueprint("publishers", __name__)
ITEMS_PER_PAGE = 50


@publishers_bp.route("/publishers", methods=["GET"])
def publishers_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    # Get filter parameters
    headquarters_region_id = request.args.get('headquarters_region_id', type=int)
    search = request.args.get('search', type=str)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'publisher_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_publishers_count(headquarters_region_id=headquarters_region_id, search=search)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get publishers with filters and sorting
    publishers = get_all_publishers(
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
        "publishers/index.html",
        publishers=publishers,
        active_page="publishers",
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


@publishers_bp.route("/publishers/new", methods=["GET"])
def publishers_new():
    regions = get_all_regions(limit=1000, offset=0)
    
    return render_template(
        "publishers/publisher_form.html",
        regions=regions,
        active_page="publishers"
    )


@publishers_bp.route("/publishers/<int:id>/edit", methods=["GET"])
def publishers_edit(id):
    publisher = get_publisher_by_id(id)
    
    if publisher is None:
        flash("Publisher not found.", "error")
        return redirect(url_for("publishers.publishers_index"))
    
    regions = get_all_regions(limit=1000, offset=0)
    
    return render_template(
        "publishers/publisher_edit.html",
        publisher=publisher,
        regions=regions,
        active_page="publishers"
    )


@publishers_bp.route("/publishers/<int:id>", methods=["GET"])
def publishers_show(id):
    publisher = get_publisher_by_id(id)

    if publisher is None:
        flash("Publisher not found.", "error")
        return redirect(url_for("publishers.publishers_index"))

    return render_template("publishers/detail.html", publisher=publisher, active_page="publishers")


@publishers_bp.route("/publishers/action", methods=["POST"])
def publishers_action_handler():
    result = handle_publisher_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


