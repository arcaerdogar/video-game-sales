from config.db import get_db
from models.Regions import Regions


def get_regions_count(continent=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM regions WHERE 1=1"
    params = []
    
    if continent:
        query += " AND continent = %s"
        params.append(continent)
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_regions(limit=50, offset=0, continent=None, sort_by='region_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns
    valid_sort_columns = {
        'region_id': 'region_id',
        'region_name': 'region_name',
        'continent': 'continent',
        'currency': 'currency'
    }
    
    # Default to region_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'region_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    query = "SELECT * FROM regions WHERE 1=1"
    params = []
    
    if continent:
        query += " AND continent = %s"
        params.append(continent)
    
    query += f" ORDER BY {sort_column} {sort_order}"
    query += " LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()
    cursor.close()
    return [Regions(*row) for row in rows]


def get_distinct_continents():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT DISTINCT continent FROM regions ORDER BY continent;")
    rows = cursor.fetchall()
    cursor.close()
    return [row[0] for row in rows if row[0]]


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
