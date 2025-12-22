from flask import url_for

from config.db import get_db
from repositories.platform_repo import (
    create_platform,
    update_platform,
    delete_platform,
)
from utils.validation import (
    safe_int,
    validate_name,
    validate_release_year,
    validate_manufacturer_id,
    validate_generation,
)

def handle_platform_action(form):
    action = form.get("action")
    platform_id = form.get("id")

    match action:
        case "CREATE":
            name = form.get("platform_name")
            manufacturer_id = form.get("manufacturer_id")
            release_year = form.get("release_year")
            generation = form.get("generation")
            
            # Validate platform name
            is_valid, error_msg = validate_name(name, "Platform name", min_length=1, max_length=120)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_index")
                }

            # Convert and validate IDs
            manufacturer_id = safe_int(manufacturer_id)
            release_year = safe_int(release_year)
            generation = safe_int(generation)

            is_valid, error_msg = validate_manufacturer_id(manufacturer_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_index")
                }

            is_valid, error_msg = validate_release_year(release_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_index")
                }

            is_valid, error_msg = validate_generation(generation)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_index")
                }

            # Transaction: Create platform atomically
            db = get_db()
            try:
                new_id = create_platform(
                    name,
                    manufacturer_id,
                    release_year,
                    generation,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": f"Platform '{name}' created.",
                    "redirect": url_for("platforms.platforms_show", id=new_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to create platform: {str(e)}",
                    "redirect": url_for("platforms.platforms_index"),
                }

        case "UPDATE":
            platform_id = safe_int(platform_id)
            if not platform_id or platform_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid platform ID.",
                    "redirect": url_for("platforms.platforms_index")
                }

            name = form.get("platform_name")
            manufacturer_id = form.get("manufacturer_id")
            release_year = form.get("release_year")
            generation = form.get("generation")

            # Validate platform name
            is_valid, error_msg = validate_name(name, "Platform name", min_length=1, max_length=120)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_show", id=platform_id)
                }

            # Convert and validate IDs
            manufacturer_id = safe_int(manufacturer_id)
            release_year = safe_int(release_year)
            generation = safe_int(generation)

            is_valid, error_msg = validate_manufacturer_id(manufacturer_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_show", id=platform_id)
                }

            is_valid, error_msg = validate_release_year(release_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_show", id=platform_id)
                }

            is_valid, error_msg = validate_generation(generation)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("platforms.platforms_show", id=platform_id)
                }
            
            # Transaction: Update platform atomically
            db = get_db()
            try:
                update_platform(
                    platform_id,
                    name,
                    manufacturer_id,
                    release_year,
                    generation,
                )
                db.commit()

                return {
                    "status": "success",
                    "message": "Platform updated successfully.",
                    "redirect": url_for("platforms.platforms_show", id=platform_id),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update platform: {str(e)}",
                    "redirect": url_for("platforms.platforms_show", id=platform_id),
                }

        case "DELETE":
            platform_id = safe_int(platform_id)
            if not platform_id or platform_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid platform ID.",
                    "redirect": url_for("platforms.platforms_index")
                }

            # Transaction: Delete platform atomically
            db = get_db()
            try:
                delete_platform(platform_id)
                db.commit()

                return {
                    "status": "success",
                    "message": "Platform deleted.",
                    "redirect": url_for("platforms.platforms_index"),
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to delete platform: {str(e)}",
                    "redirect": url_for("platforms.platforms_index"),
                }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("platforms.platforms_index"),
            }



