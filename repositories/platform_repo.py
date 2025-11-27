from config.db import get_db
from models.platform import Platform


def get_platforms_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM platforms;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_platforms(limit=50, offset=0):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM platforms ORDER BY platform_id LIMIT %s OFFSET %s;",
        (limit, offset)
    )
    rows = cursor.fetchall()
    cursor.close()
    return [Platform(*row) for row in rows]


def get_platform_by_id(platform_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM platforms WHERE platform_id = %s;",
        (platform_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Platform(*row)
    return None


def create_platform(
    platform_name,
    manufacturer_id=None,
    release_year=None,
    generation=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO platforms (
            platform_name,
            manufacturer_id,
            release_year,
            generation
        )
        VALUES (%s, %s, %s, %s)
        RETURNING platform_id;
        """,
        (platform_name, manufacturer_id, release_year, generation),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_platform(
    platform_id,
    platform_name,
    manufacturer_id=None,
    release_year=None,
    generation=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE platforms
        SET platform_name = %s,
            manufacturer_id = %s,
            release_year = %s,
            generation = %s
        WHERE platform_id = %s;
        """,
        (platform_name, manufacturer_id, release_year, generation, platform_id),
    )
    db.commit()
    cursor.close()


def delete_platform(platform_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM platforms WHERE platform_id = %s;",
        (platform_id,),
    )
    db.commit()
    cursor.close()

