from flask import Blueprint, render_template, request, redirect, flash, url_for

from repositories.sales_repo import get_all_sales, get_sales_by_id
from actions.sales import handle_sales_action

sales_bp = Blueprint("sales", __name__)


@sales_bp.route("/sales", methods=["GET"])
def sales_index():
    sales_list = get_all_sales()
    # TODO: sales/index.html template
    return render_template("sales/index.html", sales=sales_list)


@sales_bp.route("/sales/<int:id>", methods=["GET"])
def sales_show(id):
    sales = get_sales_by_id(id)

    if sales is None:
        flash("Sales record not found.", "error")
        return redirect(url_for("sales.sales_index"))

    # TODO: sales/detail.html template
    return render_template("sales/detail.html", sales=sales)


@sales_bp.route("/sales/action", methods=["POST"])
def sales_action_handler():
    result = handle_sales_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])


