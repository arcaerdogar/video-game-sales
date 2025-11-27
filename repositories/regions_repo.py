from config.db import get_db
from models.Regions import Regions


def get_regions_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM regions;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_regions(limit=50, offset=0):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM regions ORDER BY region_id LIMIT %s OFFSET %s;",
        (limit, offset)
    )
    rows = cursor.fetchall()
    cursor.close()
    return [Regions(*row) for row in rows]


def get_region_by_id(region_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM regions WHERE region_id = %s;",
        (region_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Regions(*row)
    return None


def create_region(
    region_name,
    continent,
    currency,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO regions (
            region_name,
            continent,
            currency
        )
        VALUES (%s, %s, %s)
        RETURNING region_id;
        """,
        (region_name, continent, currency),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_region(
    region_id,
    region_name,
    continent,
    currency,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE regions
        SET region_name = %s,
            continent = %s,
            currency = %s
        WHERE region_id = %s;
        """,
        (region_name, continent, currency, region_id),
    )
    db.commit()
    cursor.close()


def delete_region(region_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM regions WHERE region_id = %s;",
        (region_id,),
    )
    db.commit()
    cursor.close()
