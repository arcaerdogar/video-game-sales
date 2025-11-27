from flask import Blueprint, render_template, request, redirect, flash, url_for
import math

from repositories.sales_repo import get_all_sales, get_sales_by_id, get_sales_count
from actions.sales import handle_sales_action

sales_bp = Blueprint("sales", __name__)
ITEMS_PER_PAGE = 50


@sales_bp.route("/sales", methods=["GET"])
def sales_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    total_count = get_sales_count()
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE)
    offset = (page - 1) * ITEMS_PER_PAGE
    
    sales_list = get_all_sales(limit=ITEMS_PER_PAGE, offset=offset)
    return render_template(
        "sales/index.html",
        sales=sales_list,
        active_page="sales",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count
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


