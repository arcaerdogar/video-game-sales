from flask import url_for

from repositories.regions_repo import (
    create_region,
    update_region,
    delete_region,
)


def handle_region_action(form):
    action = form.get("action")
    region_id = form.get("id")

    match action:
        case "CREATE":
            name = form.get("region_name")
            continent = form.get("continent")
            currency = form.get("currency")

            new_id = create_region(
                name,
                continent,
                currency,
            )

            return {
                "status": "success",
                "message": f"Region '{name}' created.",
                "redirect": url_for("regions.regions_show", id=new_id),
            }

        case "UPDATE":
            region_id = int(region_id) if region_id else None
            update_region(
                region_id,
                form.get("region_name"),
                form.get("continent"),
                form.get("currency"),
            )

            return {
                "status": "success",
                "message": "Region updated successfully.",
                "redirect": url_for("regions.regions_show", id=region_id),
            }

        case "DELETE":
            region_id = int(region_id) if region_id else None
            delete_region(region_id)

            return {
                "status": "success",
                "message": "Region deleted.",
                "redirect": url_for("regions.regions_index"),
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("regions.regions_index"),
            }



