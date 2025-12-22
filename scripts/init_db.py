import psycopg2
import os
from dotenv import load_dotenv

load_dotenv();

def init_db():
    try:
        conn = psycopg2.connect(            
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            sslmode=os.getenv("DB_SSL_MODE"),
        )
        cur = conn.cursor()

        print("Deleting existing tables...")

        cur.execute("""
        DROP TABLE IF EXISTS sales; 
        DROP TABLE IF EXISTS games;
        DROP TABLE IF EXISTS publishers;
        DROP TABLE IF EXISTS platforms;
        DROP TABLE IF EXISTS manufacturers;
        DROP TABLE IF EXISTS regions;
        """)

        print("Creating tables...")

        cur.execute("""
        CREATE TABLE IF NOT EXISTS regions (
            region_id SERIAL PRIMARY KEY,
            region_name VARCHAR(100) NOT NULL,
            continent VARCHAR(100) NOT NULL,
            currency VARCHAR(50) NOT NULL
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS manufacturers (
            manufacturer_id SERIAL PRIMARY KEY,
            headquarters_region_id INTEGER,
            manufacturer_name VARCHAR(150) UNIQUE NOT NULL,
            founded_year INTEGER,
            num_employees INTEGER,
            FOREIGN KEY (headquarters_region_id)
                REFERENCES regions(region_id) ON DELETE SET NULL
        );
        """)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id SERIAL PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,     
            password_hash VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_admin BOOLEAN DEFAULT FALSE,
            last_login TIMESTAMP,
            bio TEXT,
                               
        );
        """)        

        cur.execute("""
        CREATE TABLE IF NOT EXISTS platforms (
            platform_id SERIAL PRIMARY KEY,
            manufacturer_id INTEGER,
            platform_name VARCHAR(120) UNIQUE NOT NULL,
            release_year INTEGER,
            generation INTEGER,
            FOREIGN KEY (manufacturer_id)
                REFERENCES manufacturers(manufacturer_id) ON DELETE SET NULL
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id SERIAL PRIMARY KEY,
            headquarters_region_id INTEGER,
            publisher_name VARCHAR(255) NOT NULL UNIQUE,
            founded_year INTEGER,
            website VARCHAR(255),
            FOREIGN KEY (headquarters_region_id)
                REFERENCES regions(region_id) ON DELETE SET NULL
        );
        """)

        # Create sales table first (without game_id foreign key initially)
        cur.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sales_id SERIAL PRIMARY KEY,
            game_id INTEGER,
            na_sales DECIMAL(6,2),
            eu_sales DECIMAL(6,2),
            jp_sales DECIMAL(6,2),
            other_sales DECIMAL(6,2),
            global_sales DECIMAL(6,2)
        );
        """)

        # Create games table with sales_id foreign key
        cur.execute("""
        CREATE TABLE IF NOT EXISTS games (
            game_id SERIAL PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            genre VARCHAR(100) NOT NULL,
            release_year INTEGER,
            platform_id INTEGER,
            publisher_id INTEGER,
            sales_id INTEGER NOT NULL,
            FOREIGN KEY (platform_id) REFERENCES platforms(platform_id)
                ON DELETE CASCADE,
            FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
                ON DELETE SET NULL,
            FOREIGN KEY (sales_id) REFERENCES sales(sales_id)
                ON DELETE RESTRICT
        );
        """)

        conn.commit()
        cur.close()
        conn.close()

        print("Database initialized successfully!")

    except Exception as e:
        print("Error initializing database:", e)

if __name__ == "__main__":
    init_db()
