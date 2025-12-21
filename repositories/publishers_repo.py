from config.db import get_db
from models.Publishers import Publishers


def get_publishers_count(headquarters_region_id=None, search=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM publishers pub WHERE 1=1"
    params = []
    
    if headquarters_region_id:
        query += " AND pub.headquarters_region_id = %s"
        params.append(headquarters_region_id)
    if search:
        query += " AND pub.publisher_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_publishers(limit=50, offset=0, headquarters_region_id=None, search=None, sort_by='publisher_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns - map to actual table columns for JOIN queries
    valid_sort_columns = {
        'publisher_id': 'pub.publisher_id',
        'publisher_name': 'pub.publisher_name',
        'founded_year': 'pub.founded_year',
        'headquarters_region_id': 'pub.headquarters_region_id',
        'region_name': 'r.region_name'
    }
    
    # Default to publisher_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'pub.publisher_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    # Use LEFT JOIN to get region name
    query = """
        SELECT 
            pub.publisher_id,
            pub.headquarters_region_id,
            pub.publisher_name,
            pub.founded_year,
            pub.website,
            r.region_name
        FROM publishers pub
        LEFT JOIN regions r ON pub.headquarters_region_id = r.region_id
        WHERE 1=1
    """
    params = []
    
    if headquarters_region_id:
        query += " AND pub.headquarters_region_id = %s"
        params.append(headquarters_region_id)
    if search:
        query += " AND pub.publisher_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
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
