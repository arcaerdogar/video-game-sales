from flask import url_for

from config.db import get_db
from repositories.publishers_repo import (
    create_publisher,
    update_publisher,
    delete_publisher,
)
from utils.validation import (
    safe_int,
    validate_name,
    validate_founded_year,
    validate_website,
    validate_region_id,
)

def handle_publisher_action(form):
    action = form.get("action")
    publisher_id = form.get("id")

    match action:
        case "CREATE":
            name = form.get("publisher_name")
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            website = form.get("website")
            
            # Validate publisher name
            is_valid, error_msg = validate_name(name, "Publisher name", min_length=1, max_length=255)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_index")
                }

            # Convert and validate IDs
            headquarters_region_id = safe_int(headquarters_region_id)
            founded_year = safe_int(founded_year)

            is_valid, error_msg = validate_region_id(headquarters_region_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_index")
                }

            is_valid, error_msg = validate_founded_year(founded_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_index")
                }

            is_valid, error_msg = validate_website(website)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_index")
                }

            # Transaction: Create publisher atomically
            db = get_db()
            try:
                new_id = create_publisher(
                    name,
                    headquarters_region_id,
                    founded_year,
                    website,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": f"Publisher '{name}' created.",
                    "redirect": url_for("publishers.publishers_show", id=new_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to create publisher: {str(e)}",
                    "redirect": url_for("publishers.publishers_index"),
                }

        case "UPDATE":
            publisher_id = safe_int(publisher_id)
            if not publisher_id or publisher_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid publisher ID.",
                    "redirect": url_for("publishers.publishers_index")
                }

            name = form.get("publisher_name")
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            website = form.get("website")

            # Validate publisher name
            is_valid, error_msg = validate_name(name, "Publisher name", min_length=1, max_length=255)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_show", id=publisher_id)
                }

            # Convert and validate IDs
            headquarters_region_id = safe_int(headquarters_region_id)
            founded_year = safe_int(founded_year)

            is_valid, error_msg = validate_region_id(headquarters_region_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_show", id=publisher_id)
                }

            is_valid, error_msg = validate_founded_year(founded_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_show", id=publisher_id)
                }

            is_valid, error_msg = validate_website(website)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("publishers.publishers_show", id=publisher_id)
                }
            
            # Transaction: Update publisher atomically
            db = get_db()
            try:
                update_publisher(
                    publisher_id,
                    name,
                    headquarters_region_id,
                    founded_year,
                    website,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": "Publisher updated successfully.",
                    "redirect": url_for("publishers.publishers_show", id=publisher_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update publisher: {str(e)}",
                    "redirect": url_for("publishers.publishers_show", id=publisher_id),
                }

        case "DELETE":
            publisher_id = safe_int(publisher_id)
            if not publisher_id or publisher_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid publisher ID.",
                    "redirect": url_for("publishers.publishers_index")
                }

            # Transaction: Delete publisher atomically
            db = get_db()
            try:
                delete_publisher(publisher_id)
                db.commit()

                return {
                    "status": "success",
                    "message": "Publisher deleted.",
                    "redirect": url_for("publishers.publishers_index"),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to delete publisher: {str(e)}",
                    "redirect": url_for("publishers.publishers_index"),
                }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("publishers.publishers_index"),
            }



