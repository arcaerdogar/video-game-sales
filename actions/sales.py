from flask import url_for

from config.db import get_db
from repositories.sales_repo import (
    create_sales,
    update_sales,
    delete_sales,
)
from utils.validation import (
    safe_int,
    safe_float,
    validate_game_id,
    validate_sales_value,
)


def handle_sales_action(form):
    action = form.get("action")
    sales_id = form.get("id")

    match action:
        case "CREATE":
            # CREATE action is no longer supported - each game can only have one sales record
            # Sales records are created automatically when games are created
            return {
                "status": "error",
                "message": "Cannot create sales record directly. Each game can only have one sales record, which is created automatically with the game.",
                "redirect": url_for("sales.sales_index")
            }

        case "UPDATE":
            sales_id = safe_int(sales_id)
            if not sales_id or sales_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid sales ID.",
                    "redirect": url_for("sales.sales_index")
                }

            game_id = form.get("game_id")
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")
            
            # Validate and convert game_id
            game_id = safe_int(game_id)
            is_valid, error_msg = validate_game_id(game_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("sales.sales_show", id=sales_id)
                }

            # Convert sales to float
            na_sales = safe_float(na_sales)
            eu_sales = safe_float(eu_sales)
            jp_sales = safe_float(jp_sales)
            other_sales = safe_float(other_sales)

            # Validate sales values
            is_valid, error_msg = validate_sales_value(na_sales, "NA Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("sales.sales_show", id=sales_id)
                }

            is_valid, error_msg = validate_sales_value(eu_sales, "EU Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("sales.sales_show", id=sales_id)
                }

            is_valid, error_msg = validate_sales_value(jp_sales, "JP Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("sales.sales_show", id=sales_id)
                }

            is_valid, error_msg = validate_sales_value(other_sales, "Other Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("sales.sales_show", id=sales_id)
                }
            
            # Calculate global_sales automatically
            global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
            global_sales = global_sales if global_sales > 0 else None
            
            # Transaction: Update sales atomically
            db = get_db()
            try:
                update_sales(
                    sales_id,
                    game_id,
                    na_sales,
                    eu_sales,
                    jp_sales,
                    other_sales,
                    global_sales,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": "Sales record updated successfully.",
                    "redirect": url_for("sales.sales_show", id=sales_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update sales record: {str(e)}",
                    "redirect": url_for("sales.sales_show", id=sales_id),
                }

        case "DELETE":
            # DELETE action is no longer supported - each game must have exactly one sales record
            return {
                "status": "error",
                "message": "Cannot delete sales record. Each game must have exactly one sales record.",
                "redirect": url_for("sales.sales_index")
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("sales.sales_index"),
            }



