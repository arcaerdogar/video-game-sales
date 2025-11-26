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
            update_platform(
                platform_id,
                form.get("platform_name"),
                form.get("manufacturer_id"),
                form.get("release_year"),
                form.get("generation"),
            )

            return {
                "status": "success",
                "message": "Platform updated successfully.",
                "redirect": url_for("platforms.platforms_show", id=platform_id),
            }

        case "DELETE":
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



