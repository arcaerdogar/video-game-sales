from config.db import get_db
from models.manufacturer import Manufacturer


def get_manufacturers_count(headquarters_region_id=None, search=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM manufacturers WHERE 1=1"
    params = []
    
    if headquarters_region_id:
        query += " AND headquarters_region_id = %s"
        params.append(headquarters_region_id)
    if search:
        query += " AND manufacturer_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_manufacturers(limit=50, offset=0, headquarters_region_id=None, search=None, sort_by='manufacturer_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns
    valid_sort_columns = {
        'manufacturer_id': 'manufacturer_id',
        'manufacturer_name': 'manufacturer_name',
        'founded_year': 'founded_year',
        'num_employees': 'num_employees',
        'headquarters_region_id': 'headquarters_region_id'
    }
    
    # Default to manufacturer_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'manufacturer_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    query = "SELECT * FROM manufacturers WHERE 1=1"
    params = []
    
    if headquarters_region_id:
        query += " AND headquarters_region_id = %s"
        params.append(headquarters_region_id)
    if search:
        query += " AND manufacturer_name ILIKE %s"
        search_pattern = f"%{search}%"
        params.append(search_pattern)
    
    query += f" ORDER BY {sort_column} {sort_order}"
    query += " LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    cursor.execute(query, tuple(params))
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

