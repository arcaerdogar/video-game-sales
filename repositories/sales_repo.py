from config.db import get_db
from models.Sales import Sales


def get_sales_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_sales(limit=50, offset=0):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            s.sales_id,
            s.game_id,
            s.na_sales,
            s.eu_sales,
            s.jp_sales,
            s.other_sales,
            s.global_sales,
            g.title as game_title
        FROM sales s
        LEFT JOIN games g ON s.game_id = g.game_id
        ORDER BY s.sales_id
        LIMIT %s OFFSET %s;
        """,
        (limit, offset)
    )
    rows = cursor.fetchall()
    cursor.close()
    
    sales_list = []
    for row in rows:
        sales_list.append({
            'sales_id': row[0],
            'game_id': row[1],
            'na_sales': float(row[2]) if row[2] else 0.0,
            'eu_sales': float(row[3]) if row[3] else 0.0,
            'jp_sales': float(row[4]) if row[4] else 0.0,
            'other_sales': float(row[5]) if row[5] else 0.0,
            'global_sales': float(row[6]) if row[6] else 0.0,
            'game_title': row[7] if row[7] else 'N/A'
        })
    
    return sales_list


def get_sales_by_id(sales_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            s.sales_id,
            s.game_id,
            s.na_sales,
            s.eu_sales,
            s.jp_sales,
            s.other_sales,
            s.global_sales,
            g.title as game_title
        FROM sales s
        LEFT JOIN games g ON s.game_id = g.game_id
        WHERE s.sales_id = %s;
        """,
        (sales_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return {
            'sales_id': row[0],
            'game_id': row[1],
            'na_sales': float(row[2]) if row[2] else 0.0,
            'eu_sales': float(row[3]) if row[3] else 0.0,
            'jp_sales': float(row[4]) if row[4] else 0.0,
            'other_sales': float(row[5]) if row[5] else 0.0,
            'global_sales': float(row[6]) if row[6] else 0.0,
            'game_title': row[7] if row[7] else 'N/A'
        }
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


def get_sales_by_game_id(game_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            s.sales_id,
            s.game_id,
            s.na_sales,
            s.eu_sales,
            s.jp_sales,
            s.other_sales,
            s.global_sales
        FROM sales s
        WHERE s.game_id = %s;
        """,
        (game_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return {
            'sales_id': row[0],
            'game_id': row[1],
            'na_sales': float(row[2]) if row[2] else 0.0,
            'eu_sales': float(row[3]) if row[3] else 0.0,
            'jp_sales': float(row[4]) if row[4] else 0.0,
            'other_sales': float(row[5]) if row[5] else 0.0,
            'global_sales': float(row[6]) if row[6] else 0.0
        }
    return None


def delete_sales(sales_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM sales WHERE sales_id = %s;",
        (sales_id,),
    )
    db.commit()
    cursor.close()
