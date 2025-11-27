from config.db import get_db
from models.Publishers import Publishers


def get_publishers_count(headquarters_region_id=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM publishers WHERE 1=1"
    params = []
    
    if headquarters_region_id:
        query += " AND headquarters_region_id = %s"
        params.append(headquarters_region_id)
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_publishers(limit=50, offset=0, headquarters_region_id=None, sort_by='publisher_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns
    valid_sort_columns = {
        'publisher_id': 'publisher_id',
        'publisher_name': 'publisher_name',
        'founded_year': 'founded_year',
        'headquarters_region_id': 'headquarters_region_id'
    }
    
    # Default to publisher_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'publisher_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    query = "SELECT * FROM publishers WHERE 1=1"
    params = []
    
    if headquarters_region_id:
        query += " AND headquarters_region_id = %s"
        params.append(headquarters_region_id)
    
    query += f" ORDER BY {sort_column} {sort_order}"
    query += " LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    cursor.execute(query, tuple(params))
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
