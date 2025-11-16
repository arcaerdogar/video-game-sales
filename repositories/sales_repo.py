from config.db import get_db
from models.Sales import Sales


def get_all_sales():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM sales ORDER BY sales_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Sales(*row) for row in rows]


def get_sales_by_id(sales_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM sales WHERE sales_id = %s;", (sales_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Sales(*row)
    return None