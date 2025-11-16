from config.db import get_db
from models.manufacturer import Manufacturer

def get_all_manufacturers():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM manufacturers ORDER BY manufacturer_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Manufacturer(*row) for row in rows]

def get_manufacturer_by_id(manufacturer_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM manufacturers WHERE manufacturer_id = %s;", (manufacturer_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Manufacturer(*row)
    return None
