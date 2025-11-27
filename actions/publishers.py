from flask import url_for

from repositories.publishers_repo import (
    create_publisher,
    update_publisher,
    delete_publisher,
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
            
            headquarters_region_id = int(headquarters_region_id) if headquarters_region_id else None
            founded_year = int(founded_year) if founded_year else None

            new_id = create_publisher(
                name,
                headquarters_region_id,
                founded_year,
                website,
            )

            return {
                "status": "success",
                "message": f"Publisher '{name}' created.",
                "redirect": url_for("publishers.publishers_show", id=new_id),
            }

        case "UPDATE":
            publisher_id = int(publisher_id) if publisher_id else None
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            
            headquarters_region_id = int(headquarters_region_id) if headquarters_region_id else None
            founded_year = int(founded_year) if founded_year else None
            
            update_publisher(
                publisher_id,
                form.get("publisher_name"),
                headquarters_region_id,
                founded_year,
                form.get("website"),
            )

            return {
                "status": "success",
                "message": "Publisher updated successfully.",
                "redirect": url_for("publishers.publishers_show", id=publisher_id),
            }

        case "DELETE":
            publisher_id = int(publisher_id) if publisher_id else None
            delete_publisher(publisher_id)

            return {
                "status": "success",
                "message": "Publisher deleted.",
                "redirect": url_for("publishers.publishers_index"),
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("publishers.publishers_index"),
            }



