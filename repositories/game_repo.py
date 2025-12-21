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
    NOTE: This function does NOT commit. Caller must handle transaction.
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
    cursor.close()
    return new_id


def update_game(game_id, title, genre, release_year, platform_id=None, publisher_id=None):
    """
    Update an existing game.
    NOTE: This function does NOT commit. Caller must handle transaction.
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
    cursor.close()


def delete_game(game_id):
    """
    Delete a game by id (and related sales).
    NOTE: This function does NOT commit. Caller must handle transaction.
    """
    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute("DELETE FROM sales WHERE game_id = %s;", (game_id,))
        cursor.execute("DELETE FROM games WHERE game_id = %s;", (game_id,))
    except Exception as e:
        cursor.close()
        raise
    cursor.close()


def duplicate_game(game_id):
    """
    Duplicate a game row and return the new game_id.
    Note: this does not duplicate related sales rows.
    NOTE: This function does NOT commit. Caller must handle transaction.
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
    cursor.close()
    return new_id


def get_games_count(platform_id=None, genre=None, publisher_id=None, search=None):
    db = get_db()
    cursor = db.cursor()
    
    query = "SELECT COUNT(*) FROM games g WHERE 1=1"
    params = []
    
    if platform_id:
        query += " AND g.platform_id = %s"
        params.append(platform_id)
    if genre:
        query += " AND g.genre = %s"
        params.append(genre)
    if publisher_id:
        query += " AND g.publisher_id = %s"
        params.append(publisher_id)
    if search:
        query += " AND (g.title ILIKE %s OR g.genre ILIKE %s)"
        search_pattern = f"%{search}%"
        params.extend([search_pattern, search_pattern])
    
    cursor.execute(query, tuple(params))
    count = cursor.fetchone()[0]
    cursor.close()
    return count


def get_all_games_with_details(limit=50, offset=0, platform_id=None, genre=None, publisher_id=None, search=None, sort_by='game_id', sort_order='ASC'):
    db = get_db()
    cursor = db.cursor()
    
    # Valid sort columns
    valid_sort_columns = {
        'game_id': 'g.game_id',
        'title': 'g.title',
        'genre': 'g.genre',
        'release_year': 'g.release_year',
        'platform_name': 'p.platform_name',
        'publisher_name': 'pub.publisher_name',
        'global_sales': 'COALESCE(s.global_sales, 0)'
    }
    
    # Default to game_id if invalid
    sort_column = valid_sort_columns.get(sort_by, 'g.game_id')
    sort_order = 'DESC' if sort_order.upper() == 'DESC' else 'ASC'
    
    query = """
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
        WHERE 1=1
    """
    
    params = []
    
    if platform_id:
        query += " AND g.platform_id = %s"
        params.append(platform_id)
    if genre:
        query += " AND g.genre = %s"
        params.append(genre)
    if publisher_id:
        query += " AND g.publisher_id = %s"
        params.append(publisher_id)
    if search:
        query += " AND (g.title ILIKE %s OR g.genre ILIKE %s)"
        search_pattern = f"%{search}%"
        params.extend([search_pattern, search_pattern])
    
    query += f" ORDER BY {sort_column} {sort_order}"
    query += " LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    cursor.execute(query, tuple(params))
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


def get_distinct_genres():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT DISTINCT genre FROM games ORDER BY genre;")
    rows = cursor.fetchall()
    cursor.close()
    return [row[0] for row in rows if row[0]]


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
            p.platform_id as platform_id_full,
            p.release_year as platform_release_year,
            p.generation as platform_generation,
            p.manufacturer_id as platform_manufacturer_id,
            m.manufacturer_id as manufacturer_id_full,
            m.manufacturer_name,
            m.founded_year as manufacturer_founded_year,
            m.num_employees,
            m.headquarters_region_id as manufacturer_region_id,
            mr.region_id as manufacturer_region_id_full,
            mr.region_name as manufacturer_region_name,
            mr.continent as manufacturer_region_continent,
            mr.currency as manufacturer_region_currency,
            pub.publisher_id as publisher_id_full,
            pub.publisher_name,
            pub.founded_year as publisher_founded_year,
            pub.website,
            pub.headquarters_region_id as publisher_region_id,
            pr.region_id as publisher_region_id_full,
            pr.region_name as publisher_region_name,
            pr.continent as publisher_region_continent,
            pr.currency as publisher_region_currency,
            COALESCE(s.na_sales, 0) as na_sales,
            COALESCE(s.eu_sales, 0) as eu_sales,
            COALESCE(s.jp_sales, 0) as jp_sales,
            COALESCE(s.other_sales, 0) as other_sales,
            COALESCE(s.global_sales, 0) as global_sales
        FROM games g
        LEFT JOIN platforms p ON g.platform_id = p.platform_id
        LEFT JOIN manufacturers m ON p.manufacturer_id = m.manufacturer_id
        LEFT JOIN regions mr ON m.headquarters_region_id = mr.region_id
        LEFT JOIN publishers pub ON g.publisher_id = pub.publisher_id
        LEFT JOIN regions pr ON pub.headquarters_region_id = pr.region_id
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
            'platform_id_full': row[7],
            'platform_release_year': row[8],
            'platform_generation': row[9],
            'platform_manufacturer_id': row[10],
            'manufacturer_id': row[11],
            'manufacturer_name': row[12] if row[12] else 'N/A',
            'manufacturer_founded_year': row[13],
            'manufacturer_num_employees': row[14],
            'manufacturer_region_id': row[15],
            'manufacturer_region_id_full': row[16],
            'manufacturer_region_name': row[17] if row[17] else 'N/A',
            'manufacturer_region_continent': row[18] if row[18] else 'N/A',
            'manufacturer_region_currency': row[19] if row[19] else 'N/A',
            'publisher_id_full': row[20],
            'publisher_name': row[21] if row[21] else 'N/A',
            'publisher_founded_year': row[22],
            'publisher_website': row[23] if row[23] else None,
            'publisher_region_id': row[24],
            'publisher_region_id_full': row[25],
            'publisher_region_name': row[26] if row[26] else 'N/A',
            'publisher_region_continent': row[27] if row[27] else 'N/A',
            'publisher_region_currency': row[28] if row[28] else 'N/A',
            'na_sales': float(row[29]) if row[29] else 0.0,
            'eu_sales': float(row[30]) if row[30] else 0.0,
            'jp_sales': float(row[31]) if row[31] else 0.0,
            'other_sales': float(row[32]) if row[32] else 0.0,
            'global_sales': float(row[33]) if row[33] else 0.0
        }
    return None
