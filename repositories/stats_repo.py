from config.db import get_db


def get_total_games_count():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM games;")
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_total_global_sales():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT SUM(global_sales) FROM sales WHERE global_sales IS NOT NULL;")
    result = cursor.fetchone()[0]
    cursor.close()
    return float(result) if result else 0.0


def get_top_platform_by_sales():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT p.platform_name, SUM(s.global_sales) as total_sales
        FROM platforms p
        JOIN games g ON p.platform_id = g.platform_id
        JOIN sales s ON g.game_id = s.game_id
        WHERE s.global_sales IS NOT NULL
        GROUP BY p.platform_id, p.platform_name
        ORDER BY total_sales DESC
        LIMIT 1;
        """
    )
    row = cursor.fetchone()
    cursor.close()
    if row:
        return {
            'platform_name': row[0],
            'total_sales': float(row[1]) if row[1] else 0.0
        }
    return {'platform_name': 'N/A', 'total_sales': 0.0}


def get_top_games_by_sales(limit=5):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            g.game_id,
            g.title,
            p.platform_name,
            COALESCE(s.global_sales, 0) as global_sales
        FROM games g
        LEFT JOIN platforms p ON g.platform_id = p.platform_id
        LEFT JOIN sales s ON g.game_id = s.game_id
        WHERE s.global_sales IS NOT NULL
        ORDER BY s.global_sales DESC
        LIMIT %s;
        """,
        (limit,)
    )
    rows = cursor.fetchall()
    cursor.close()
    
    games_list = []
    for row in rows:
        games_list.append({
            'game_id': row[0],
            'title': row[1],
            'platform_name': row[2] if row[2] else 'N/A',
            'global_sales': float(row[3]) if row[3] else 0.0
        })
    
    return games_list

def get_platform_sales_percentage():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            p.platform_name,
            SUM(s.global_sales) as platform_sales,
            (SELECT SUM(global_sales) FROM sales WHERE global_sales IS NOT NULL) as total_sales
        FROM platforms p
        JOIN games g ON p.platform_id = g.platform_id
        JOIN sales s ON g.game_id = s.game_id
        WHERE s.global_sales IS NOT NULL
        GROUP BY p.platform_id, p.platform_name
        ORDER BY platform_sales DESC
        LIMIT 1;
        """
    )
    row = cursor.fetchone()
    cursor.close()
    
    if row and row[2] and row[2] > 0:
        percentage = (float(row[1]) / float(row[2])) * 100
        return round(percentage, 1)
    return 0.0

