from flask import url_for

from repositories.platform_repo import (
    create_platform,
    update_platform,
    delete_platform,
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
            
            manufacturer_id = int(manufacturer_id) if manufacturer_id else None
            release_year = int(release_year) if release_year else None
            generation = int(generation) if generation else None

            new_id = create_platform(
                name,
                manufacturer_id,
                release_year,
                generation,
            )

            return {
                "status": "success",
                "message": f"Platform '{name}' created.",
                "redirect": url_for("platforms.platforms_show", id=new_id),
            }

        case "UPDATE":
            platform_id = int(platform_id) if platform_id else None
            manufacturer_id = form.get("manufacturer_id")
            release_year = form.get("release_year")
            generation = form.get("generation")
            
            manufacturer_id = int(manufacturer_id) if manufacturer_id else None
            release_year = int(release_year) if release_year else None
            generation = int(generation) if generation else None
            
            update_platform(
                platform_id,
                form.get("platform_name"),
                manufacturer_id,
                release_year,
                generation,
            )

            return {
                "status": "success",
                "message": "Platform updated successfully.",
                "redirect": url_for("platforms.platforms_show", id=platform_id),
            }

        case "DELETE":
            platform_id = int(platform_id) if platform_id else None
            delete_platform(platform_id)

            return {
                "status": "success",
                "message": "Platform deleted.",
                "redirect": url_for("platforms.platforms_index"),
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("platforms.platforms_index"),
            }



