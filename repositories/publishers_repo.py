from config.db import get_db
from models.Publishers import Publishers


def get_all_publishers():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM publishers ORDER BY publisher_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Publishers(*row) for row in rows]

def get_publisher_by_id(publisher_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM publishers WHERE publisher_id = %s;", (publisher_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Publishers(*row)
    return None