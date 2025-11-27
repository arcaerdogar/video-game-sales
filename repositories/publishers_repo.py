from config.db import get_db
from models.Publishers import Publishers


def get_publishers_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM publishers;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_publishers(limit=50, offset=0):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM publishers ORDER BY publisher_id LIMIT %s OFFSET %s;",
        (limit, offset)
    )
    rows = cursor.fetchall()
    cursor.close()
    return [Publishers(*row) for row in rows]


def get_publisher_by_id(publisher_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM publishers WHERE publisher_id = %s;",
        (publisher_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Publishers(*row)
    return None


def create_publisher(
    publisher_name,
    headquarters_region_id=None,
    founded_year=None,
    website=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO publishers (
            publisher_name,
            headquarters_region_id,
            founded_year,
            website
        )
        VALUES (%s, %s, %s, %s)
        RETURNING publisher_id;
        """,
        (publisher_name, headquarters_region_id, founded_year, website),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_publisher(
    publisher_id,
    publisher_name,
    headquarters_region_id=None,
    founded_year=None,
    website=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE publishers
        SET publisher_name = %s,
            headquarters_region_id = %s,
            founded_year = %s,
            website = %s
        WHERE publisher_id = %s;
        """,
        (
            publisher_name,
            headquarters_region_id,
            founded_year,
            website,
            publisher_id,
        ),
    )
    db.commit()
    cursor.close()


def delete_publisher(publisher_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM publishers WHERE publisher_id = %s;",
        (publisher_id,),
    )
    db.commit()
    cursor.close()
