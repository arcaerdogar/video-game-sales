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
