from flask import url_for

from repositories.manufacturer_repo import (
    create_manufacturer,
    update_manufacturer,
    delete_manufacturer,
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

            new_id = create_manufacturer(
                name,
                headquarters_region_id,
                founded_year,
                num_employees,
            )

            return {
                "status": "success",
                "message": f"Manufacturer '{name}' created.",
                "redirect": url_for("manufacturers.manufacturers_show", id=new_id),
            }

        case "UPDATE":
            update_manufacturer(
                manufacturer_id,
                form.get("manufacturer_name"),
                form.get("headquarters_region_id"),
                form.get("founded_year"),
                form.get("num_employees"),
            )

            return {
                "status": "success",
                "message": "Manufacturer updated successfully.",
                "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id),
            }

        case "DELETE":
            delete_manufacturer(manufacturer_id)

            return {
                "status": "success",
                "message": "Manufacturer deleted.",
                "redirect": url_for("manufacturers.manufacturers_index"),
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("manufacturers.manufacturers_index"),
            }



