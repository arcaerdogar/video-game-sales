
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