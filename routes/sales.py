from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.sales_repo import get_all_sales, get_sales_by_id, get_sales_count
from repositories.game_repo import get_all_games
from actions.sales import handle_sales_action

sales_bp = Blueprint("sales", __name__)
ITEMS_PER_PAGE = 50


@sales_bp.route("/sales", methods=["GET"])
def sales_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    # Get filter parameters
    game_id = request.args.get('game_id', type=int)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'sales_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_sales_count(game_id=game_id)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get sales with filters and sorting
    sales_list = get_all_sales(
        limit=ITEMS_PER_PAGE,
        offset=offset,
        game_id=game_id,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # Get filter options
    games = get_all_games()
    
    return render_template(
        "sales/index.html",
        sales=sales_list,
        active_page="sales",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count,
        games=games,
        current_filters={
            'game_id': game_id,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
    )


@sales_bp.route("/sales/new", methods=["GET"])
def sales_new():
    games = get_all_games()
    
    return render_template(
        "sales/sales_form.html",
        games=games,
        active_page="sales"
    )


@sales_bp.route("/sales/<int:id>/edit", methods=["GET"])
def sales_edit(id):
    sales = get_sales_by_id(id)
    
    if sales is None:
        flash("Sales record not found.", "error")
        return redirect(url_for("sales.sales_index"))
    
    games = get_all_games()
    
    return render_template(
        "sales/sales_edit.html",
        sales=sales,
        games=games,
        active_page="sales"
    )


@sales_bp.route("/sales/<int:id>", methods=["GET"])
def sales_show(id):
    sales = get_sales_by_id(id)

    if sales is None:
        flash("Sales record not found.", "error")
        return redirect(url_for("sales.sales_index"))

    return render_template("sales/detail.html", sales=sales, active_page="sales")


@sales_bp.route("/sales/action", methods=["POST"])
def sales_action_handler():
    result = handle_sales_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


