import csv
import os
import sys
import psycopg2
from dotenv import load_dotenv
import kagglehub

# Add parent directory to path to import utils
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.validation import safe_int, safe_float

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT"),
    "sslmode": os.getenv("DB_SSL_MODE", "require"),
}


def connect_db():
    return psycopg2.connect(**DB_CONFIG)


def load_existing_platforms(cur):
    cur.execute("SELECT platform_id, platform_name FROM platforms;")
    return {name: pid for pid, name in cur.fetchall()}


def load_existing_publishers(cur):
    cur.execute("SELECT publisher_id, publisher_name FROM publishers;")
    return {name: pid for pid, name in cur.fetchall()}


def get_or_create_platform(cur, name, cache):
    if name in cache:
        return cache[name]

    cur.execute("""
        INSERT INTO platforms (platform_name)
        VALUES (%s)
        ON CONFLICT (platform_name) DO NOTHING
        RETURNING platform_id;
    """, (name,))

    row = cur.fetchone()

    if row:
        cache[name] = row[0]
        return row[0]

    cur.execute("SELECT platform_id FROM platforms WHERE platform_name=%s;", (name,))
    platform_id = cur.fetchone()[0]
    cache[name] = platform_id
    return platform_id


def get_or_create_publisher(cur, name, cache):
    if name in cache:
        return cache[name]

    cur.execute("""
        INSERT INTO publishers (publisher_name)
        VALUES (%s)
        ON CONFLICT (publisher_name) DO NOTHING
        RETURNING publisher_id;
    """, (name,))

    row = cur.fetchone()

    if row:
        cache[name] = row[0]
        return row[0]

    cur.execute("SELECT publisher_id FROM publishers WHERE publisher_name=%s;", (name,))
    publisher_id = cur.fetchone()[0]
    cache[name] = publisher_id
    return publisher_id

def import_vgsales():
    print("Downloading dataset from KaggleHub...")

    dataset_path = kagglehub.dataset_download("gregorut/videogamesales")
    csv_path = os.path.join(dataset_path, "vgsales.csv")
    
    print("CSV loaded from:", csv_path)
    conn = connect_db()
    cur = conn.cursor()

    print("Loading caches...")
    platform_cache = load_existing_platforms(cur)
    publisher_cache = load_existing_publishers(cur)

    print("Platforms loaded:", len(platform_cache))
    print("Publishers loaded:", len(publisher_cache))

    count = 0

    with open(csv_path, encoding="ISO-8859-1") as f:
        reader = csv.DictReader(f)

        for row in reader:
            title = row["Name"]
            genre = row["Genre"]
            year = row["Year"]

            # Safely convert year
            year = safe_int(year)

            platform = row["Platform"]
            publisher = row["Publisher"]

            # Safely convert sales values
            na = safe_float(row["NA_Sales"], default=0.0)
            eu = safe_float(row["EU_Sales"], default=0.0)
            jp = safe_float(row["JP_Sales"], default=0.0)
            other = safe_float(row["Other_Sales"], default=0.0)
            global_sales = safe_float(row["Global_Sales"], default=0.0)

            platform_id = get_or_create_platform(cur, platform, platform_cache)

            publisher_id = get_or_create_publisher(cur, publisher, publisher_cache)

            cur.execute("""
                INSERT INTO games (title, genre, release_year, platform_id, publisher_id)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING game_id;
            """, (title, genre, year, platform_id, publisher_id))

            game_id = cur.fetchone()[0]

            cur.execute("""
                INSERT INTO sales (game_id, na_sales, eu_sales, jp_sales, other_sales, global_sales)
                VALUES (%s, %s, %s, %s, %s, %s);
            """, (game_id, na, eu, jp, other, global_sales))

            count += 1
            if count % 500 == 0:
                print(f"{count} rows imported...")

    conn.commit()
    cur.close()
    conn.close()

    print("IMPORT COMPLETED:", count, "rows inserted.")

if __name__ == "__main__":
    import_vgsales()
