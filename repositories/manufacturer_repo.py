from config.db import get_db
from models.manufacturer import Manufacturer


def get_manufacturers_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM manufacturers;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_manufacturers(limit=50, offset=0):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM manufacturers ORDER BY manufacturer_id LIMIT %s OFFSET %s;",
        (limit, offset)
    )
    rows = cursor.fetchall()
    cursor.close()
    return [Manufacturer(*row) for row in rows]


def get_manufacturer_by_id(manufacturer_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM manufacturers WHERE manufacturer_id = %s;",
        (manufacturer_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Manufacturer(*row)
    return None


def create_manufacturer(
    manufacturer_name,
    headquarters_region_id=None,
    founded_year=None,
    num_employees=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO manufacturers (
            manufacturer_name,
            headquarters_region_id,
            founded_year,
            num_employees
        )
        VALUES (%s, %s, %s, %s)
        RETURNING manufacturer_id;
        """,
        (manufacturer_name, headquarters_region_id, founded_year, num_employees),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_manufacturer(
    manufacturer_id,
    manufacturer_name,
    headquarters_region_id=None,
    founded_year=None,
    num_employees=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE manufacturers
        SET manufacturer_name = %s,
            headquarters_region_id = %s,
            founded_year = %s,
            num_employees = %s
        WHERE manufacturer_id = %s;
        """,
        (
            manufacturer_name,
            headquarters_region_id,
            founded_year,
            num_employees,
            manufacturer_id,
        ),
    )
    db.commit()
    cursor.close()


def delete_manufacturer(manufacturer_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM manufacturers WHERE manufacturer_id = %s;",
        (manufacturer_id,),
    )
    db.commit()
    cursor.close()

