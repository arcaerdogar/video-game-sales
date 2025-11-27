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
            
            headquarters_region_id = int(headquarters_region_id) if headquarters_region_id else None
            founded_year = int(founded_year) if founded_year else None
            num_employees = int(num_employees) if num_employees else None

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
            manufacturer_id = int(manufacturer_id) if manufacturer_id else None
            headquarters_region_id = form.get("headquarters_region_id")
            founded_year = form.get("founded_year")
            num_employees = form.get("num_employees")
            
            headquarters_region_id = int(headquarters_region_id) if headquarters_region_id else None
            founded_year = int(founded_year) if founded_year else None
            num_employees = int(num_employees) if num_employees else None
            
            update_manufacturer(
                manufacturer_id,
                form.get("manufacturer_name"),
                headquarters_region_id,
                founded_year,
                num_employees,
            )

            return {
                "status": "success",
                "message": "Manufacturer updated successfully.",
                "redirect": url_for("manufacturers.manufacturers_show", id=manufacturer_id),
            }

        case "DELETE":
            manufacturer_id = int(manufacturer_id) if manufacturer_id else None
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



