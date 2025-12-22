from flask import url_for

from config.db import get_db
from repositories.regions_repo import (
    create_region,
    update_region,
    delete_region,
)
from utils.validation import (
    safe_int,
    validate_region_fields,
)

def handle_region_action(form):
    action = form.get("action")
    region_id = form.get("id")

    match action:
        case "CREATE":
            name = form.get("region_name")
            continent = form.get("continent")
            currency = form.get("currency")

            # Validate region fields
            is_valid, error_msg = validate_region_fields(name, continent, currency)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("regions.regions_index")
                }

            # Transaction: Create region atomically
            db = get_db()
            try:
                new_id = create_region(
                    name,
                    continent,
                    currency,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": f"Region '{name}' created.",
                    "redirect": url_for("regions.regions_show", id=new_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to create region: {str(e)}",
                    "redirect": url_for("regions.regions_index"),
                }

        case "UPDATE":
            region_id = safe_int(region_id)
            if not region_id or region_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid region ID.",
                    "redirect": url_for("regions.regions_index")
                }

            name = form.get("region_name")
            continent = form.get("continent")
            currency = form.get("currency")

            # Validate region fields
            is_valid, error_msg = validate_region_fields(name, continent, currency)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("regions.regions_show", id=region_id)
                }

            # Transaction: Update region atomically
            db = get_db()
            try:
                update_region(
                    region_id,
                    name,
                    continent,
                    currency,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": "Region updated successfully.",
                    "redirect": url_for("regions.regions_show", id=region_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update region: {str(e)}",
                    "redirect": url_for("regions.regions_show", id=region_id),
                }

        case "DELETE":
            region_id = safe_int(region_id)
            if not region_id or region_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid region ID.",
                    "redirect": url_for("regions.regions_index")
                }

            # Transaction: Delete region atomically
            db = get_db()
            try:
                delete_region(region_id)
                db.commit()

                return {
                    "status": "success",
                    "message": "Region deleted.",
                    "redirect": url_for("regions.regions_index"),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to delete region: {str(e)}",
                    "redirect": url_for("regions.regions_index"),
                }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("regions.regions_index"),
            }



