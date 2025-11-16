from config.db import get_db
from models.platform import Platform

def get_all_platforms():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM platforms ORDER BY platform_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Platform(*row) for row in rows]

def get_platform_by_id(platform_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM platforms WHERE platform_id = %s;", (platform_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Platform(*row)
    return None
