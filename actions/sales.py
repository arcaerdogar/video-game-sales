from flask import url_for

from repositories.sales_repo import (
    create_sales,
    update_sales,
    delete_sales,
)


def handle_sales_action(form):
    action = form.get("action")
    sales_id = form.get("id")

    match action:
        case "CREATE":
            game_id = form.get("game_id")
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")
            global_sales = form.get("global_sales")

            new_id = create_sales(
                game_id,
                na_sales,
                eu_sales,
                jp_sales,
                other_sales,
                global_sales,
            )

            return {
                "status": "success",
                "message": "Sales record created.",
                "redirect": url_for("sales.sales_show", id=new_id),
            }

        case "UPDATE":
            update_sales(
                sales_id,
                form.get("game_id"),
                form.get("na_sales"),
                form.get("eu_sales"),
                form.get("jp_sales"),
                form.get("other_sales"),
                form.get("global_sales"),
            )

            return {
                "status": "success",
                "message": "Sales record updated successfully.",
                "redirect": url_for("sales.sales_show", id=sales_id),
            }

        case "DELETE":
            delete_sales(sales_id)

            return {
                "status": "success",
                "message": "Sales record deleted.",
                "redirect": url_for("sales.sales_index"),
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("sales.sales_index"),
            }



