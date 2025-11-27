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
            
            game_id = int(game_id) if game_id else None
            na_sales = float(na_sales) if na_sales else None
            eu_sales = float(eu_sales) if eu_sales else None
            jp_sales = float(jp_sales) if jp_sales else None
            other_sales = float(other_sales) if other_sales else None
            
            # Calculate global_sales automatically
            global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
            global_sales = global_sales if global_sales > 0 else None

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
            sales_id = int(sales_id) if sales_id else None
            game_id = form.get("game_id")
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")
            
            game_id = int(game_id) if game_id else None
            na_sales = float(na_sales) if na_sales else None
            eu_sales = float(eu_sales) if eu_sales else None
            jp_sales = float(jp_sales) if jp_sales else None
            other_sales = float(other_sales) if other_sales else None
            
            # Calculate global_sales automatically
            global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
            global_sales = global_sales if global_sales > 0 else None
            
            update_sales(
                sales_id,
                game_id,
                na_sales,
                eu_sales,
                jp_sales,
                other_sales,
                global_sales,
            )

            return {
                "status": "success",
                "message": "Sales record updated successfully.",
                "redirect": url_for("sales.sales_show", id=sales_id),
            }

        case "DELETE":
            sales_id = int(sales_id) if sales_id else None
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



