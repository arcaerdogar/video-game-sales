import os
import psycopg2
from dotenv import load_dotenv
from flask import g

load_dotenv()

def get_db():
    if "db" not in g:
        g.db = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            sslmode=os.getenv("DB_SSL_MODE"),
        )
    return g.db

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    cur = db.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS games (
        game_id SERIAL PRIMARY KEY,
        title VARCHAR(255) NOT NULL,
        genre VARCHAR(100) NOT NULL,
        release_year INTEGER NOT NULL,
        platform_id INTEGER,
        publisher_id INTEGER,
        FOREIGN KEY (platform_id) REFERENCES platforms(platform_id)
            ON DELETE CASCADE,
        FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
            ON DELETE SET NULL
    );
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        sales_id SERIAL PRIMARY KEY,
        game_id INTEGER NOT NULL,
        na_sales DECIMAL(6,2),
        eu_sales DECIMAL(6,2),
        jp_sales DECIMAL(6,2),
        other_sales DECIMAL(6,2),
        global_sales DECIMAL(6,2),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
            ON DELETE CASCADE
    );
    """)

    db.commit()
    cur.close()
