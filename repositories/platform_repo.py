from config.db import get_db
from models.platform import Platform


def get_platforms_count(manufacturer_id=None, generation=None, search=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM platforms p WHERE 1=1"
    params = []
    
    if manufacturer_id:
        query += " AND p.manufacturer_id = %s"
        params.append(manufacturer_id)
    if generation:
        query += " AND p.generation = %s"
        params.append(generation)
    if search:
        query += " AND p.platform_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_platforms(limit=50, offset=0, manufacturer_id=None, generation=None, search=None, sort_by='platform_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns - map to actual table columns for JOIN queries
    valid_sort_columns = {
        'platform_id': 'p.platform_id',
        'platform_name': 'p.platform_name',
        'release_year': 'p.release_year',
        'generation': 'p.generation',
        'manufacturer_id': 'p.manufacturer_id',
        'manufacturer_name': 'm.manufacturer_name'
    }
    
    # Default to platform_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'p.platform_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    # Use LEFT JOIN to get manufacturer name
    query = """
        SELECT 
            p.platform_id,
            p.manufacturer_id,
            p.platform_name,
            p.release_year,
            p.generation,
            m.manufacturer_name
        FROM platforms p
        LEFT JOIN manufacturers m ON p.manufacturer_id = m.manufacturer_id
        WHERE 1=1
    """
    params = []
    
    if manufacturer_id:
        query += " AND p.manufacturer_id = %s"
        params.append(manufacturer_id)
    if generation:
        query += " AND p.generation = %s"
        params.append(generation)
    if search:
        query += " AND p.platform_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
    query += f" ORDER BY {sort_column} {sort_order}"
    query += " LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()
    cursor.close()
    return [Platform(*row) for row in rows]


def get_distinct_generations():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT DISTINCT generation FROM platforms WHERE generation IS NOT NULL ORDER BY generation;")
    rows = cursor.fetchall()
    cursor.close()
    return [row[0] for row in rows if row[0]]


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

