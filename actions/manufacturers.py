from flask import url_for

from config.db import get_db
from repositories.manufacturer_repo import (
    create_manufacturer,
    update_manufacturer,
    delete_manufacturer,
)
from utils.validation import (
    safe_int,
    validate_name,
    validate_founded_year,
    validate_region_id,
    validate_num_employees,
)

def handle_manufacturer_action(form):
    action = form.get("action")
    manufacturer_id = form.get("id")

    match action:
        case "CREATE":
            name = form.get("manufacturer_name")
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            num_employees = form.get("num_employees")
            
            # Validate manufacturer name
            is_valid, error_msg = validate_name(name, "Manufacturer name", min_length=1, max_length=150)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            # Convert and validate IDs
            headquarters_region_id = safe_int(headquarters_region_id)
            founded_year = safe_int(founded_year)
            num_employees = safe_int(num_employees)

            is_valid, error_msg = validate_region_id(headquarters_region_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            is_valid, error_msg = validate_founded_year(founded_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            is_valid, error_msg = validate_num_employees(num_employees)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            # Transaction: Create manufacturer atomically
            db = get_db()
            try:
                new_id = create_manufacturer(
                    name,
                    headquarters_region_id,
                    founded_year,
                    num_employees,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": f"Manufacturer '{name}' created.",
                    "redirect": url_for("manufacturers.manufacturers_show", id=new_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to create manufacturer: {str(e)}",
                    "redirect": url_for("manufacturers.manufacturers_index"),
                }

        case "UPDATE":
            manufacturer_id = safe_int(manufacturer_id)
            if not manufacturer_id or manufacturer_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid manufacturer ID.",
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            name = form.get("manufacturer_name")
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            num_employees = form.get("num_employees")

            # Validate manufacturer name
            is_valid, error_msg = validate_name(name, "Manufacturer name", min_length=1, max_length=150)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id)
                }

            # Convert and validate IDs
            headquarters_region_id = safe_int(headquarters_region_id)
            founded_year = safe_int(founded_year)
            num_employees = safe_int(num_employees)

            is_valid, error_msg = validate_region_id(headquarters_region_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id)
                }

            is_valid, error_msg = validate_founded_year(founded_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id)
                }

            is_valid, error_msg = validate_num_employees(num_employees)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id)
                }
            
            # Transaction: Update manufacturer atomically
            db = get_db()
            try:
                update_manufacturer(
                    manufacturer_id,
                    name,
                    headquarters_region_id,
                    founded_year,
                    num_employees,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": "Manufacturer updated successfully.",
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update manufacturer: {str(e)}",
                    "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id),
                }

        case "DELETE":
            manufacturer_id = safe_int(manufacturer_id)
            if not manufacturer_id or manufacturer_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid manufacturer ID.",
                    "redirect": url_for("manufacturers.manufacturers_index")
                }

            # Transaction: Delete manufacturer atomically
            db = get_db()
            try:
                delete_manufacturer(manufacturer_id)
                db.commit()

                return {
                    "status": "success",
                    "message": "Manufacturer deleted.",
                    "redirect": url_for("manufacturers.manufacturers_index"),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to delete manufacturer: {str(e)}",
                    "redirect": url_for("manufacturers.manufacturers_index"),
                }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("manufacturers.manufacturers_index"),
            }



