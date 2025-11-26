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
    cursor.execute(
        "SELECT * FROM sales WHERE sales_id = %s;",
        (sales_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Sales(*row)
    return None


def create_sales(
    game_id,
    na_sales=None,
    eu_sales=None,
    jp_sales=None,
    other_sales=None,
    global_sales=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO sales (
            game_id,
            na_sales,
            eu_sales,
            jp_sales,
            other_sales,
            global_sales
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING sales_id;
        """,
        (game_id, na_sales, eu_sales, jp_sales, other_sales, global_sales),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_sales(
    sales_id,
    game_id,
    na_sales=None,
    eu_sales=None,
    jp_sales=None,
    other_sales=None,
    global_sales=None,
):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE sales
        SET game_id = %s,
            na_sales = %s,
            eu_sales = %s,
            jp_sales = %s,
            other_sales = %s,
            global_sales = %s
        WHERE sales_id = %s;
        """,
        (game_id, na_sales, eu_sales, jp_sales, other_sales, global_sales, sales_id),
    )
    db.commit()
    cursor.close()


def delete_sales(sales_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM sales WHERE sales_id = %s;",
        (sales_id,),
    )
    db.commit()
    cursor.close()
