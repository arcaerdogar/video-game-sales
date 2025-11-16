from config.db import get_db
from models.Regions import Regions


def get_all_regions():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM regions ORDER BY region_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Regions(*row) for row in rows]

def get_region_by_id(region_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM regions WHERE region_id = %s;", (region_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Regions(*row)
    return None