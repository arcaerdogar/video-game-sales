from config.db import get_db
from models.Games import Games


def get_all_games():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM games ORDER BY game_id;")
    rows = cursor.fetchall()
    cursor.close()
    return [Games(*row) for row in rows]


def get_game_by_id(game_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM games WHERE game_id = %s;", (game_id,))
    row = cursor.fetchone()
    cursor.close()
    if row:
        return Games(*row)
    return None


def create_game(title, genre, release_year, platform_id=None, publisher_id=None):
    """
    Insert a new game and return its generated game_id.
    """
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO games (title, genre, release_year, platform_id, publisher_id)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING game_id;
        """,
        (title, genre, release_year, platform_id, publisher_id),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def update_game(game_id, title, genre, release_year, platform_id=None, publisher_id=None):
    """
    Update an existing game.
    """
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        UPDATE games
        SET title = %s,
            genre = %s,
            release_year = %s,
            platform_id = %s,
            publisher_id = %s
        WHERE game_id = %s;
        """,
        (title, genre, release_year, platform_id, publisher_id, game_id),
    )
    db.commit()
    cursor.close()


def delete_game(game_id):
    """
    Delete a game by id.
    """
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM sales WHERE game_id = %s;", (game_id,))
    cursor.execute("DELETE FROM games WHERE game_id = %s;", (game_id,))
    db.commit()
    cursor.close()


def duplicate_game(game_id):
    """
    Duplicate a game row and return the new game_id.
    Note: this does not duplicate related sales rows.
    """
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        INSERT INTO games (title, genre, release_year, platform_id, publisher_id)
        SELECT title, genre, release_year, platform_id, publisher_id
        FROM games
        WHERE game_id = %s
        RETURNING game_id;
        """,
        (game_id,),
    )
    new_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return new_id


def get_all_games_with_details():
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            g.game_id,
            g.title,
            g.genre,
            g.release_year,
            g.platform_id,
            g.publisher_id,
            p.platform_name,
            pub.publisher_name,
            COALESCE(s.global_sales, 0) as global_sales
        FROM games g
        LEFT JOIN platforms p ON g.platform_id = p.platform_id
        LEFT JOIN publishers pub ON g.publisher_id = pub.publisher_id
        LEFT JOIN sales s ON g.game_id = s.game_id
        ORDER BY g.game_id;
        """
    )
    rows = cursor.fetchall()
    cursor.close()
    
    games_list = []
    for row in rows:
        games_list.append({
            'game_id': row[0],
            'title': row[1],
            'genre': row[2],
            'release_year': row[3],
            'platform_id': row[4],
            'publisher_id': row[5],
            'platform_name': row[6] if row[6] else 'N/A',
            'publisher_name': row[7] if row[7] else 'N/A',
            'global_sales': float(row[8]) if row[8] else 0.0
        })
    
    return games_list


def get_game_with_details_by_id(game_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        """
        SELECT 
            g.game_id,
            g.title,
            g.genre,
            g.release_year,
            g.platform_id,
            g.publisher_id,
            p.platform_name,
            pub.publisher_name,
            COALESCE(s.na_sales, 0) as na_sales,
            COALESCE(s.eu_sales, 0) as eu_sales,
            COALESCE(s.jp_sales, 0) as jp_sales,
            COALESCE(s.other_sales, 0) as other_sales,
            COALESCE(s.global_sales, 0) as global_sales
        FROM games g
        LEFT JOIN platforms p ON g.platform_id = p.platform_id
        LEFT JOIN publishers pub ON g.publisher_id = pub.publisher_id
        LEFT JOIN sales s ON g.game_id = s.game_id
        WHERE g.game_id = %s;
        """,
        (game_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    
    if row:
        return {
            'game_id': row[0],
            'title': row[1],
            'genre': row[2],
            'release_year': row[3],
            'platform_id': row[4],
            'publisher_id': row[5],
            'platform_name': row[6] if row[6] else 'N/A',
            'publisher_name': row[7] if row[7] else 'N/A',
            'na_sales': float(row[8]) if row[8] else 0.0,
            'eu_sales': float(row[9]) if row[9] else 0.0,
            'jp_sales': float(row[10]) if row[10] else 0.0,
            'other_sales': float(row[11]) if row[11] else 0.0,
            'global_sales': float(row[12]) if row[12] else 0.0
        }
    return None
