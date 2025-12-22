"""
Pytest configuration and fixtures for testing.
"""
import pytest
import os
from dotenv import load_dotenv
import psycopg2
from flask import Flask

# Load environment variables
load_dotenv()

# Test database configuration (can use same DB or separate test DB)
TEST_DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "dbname": os.getenv("DB_NAME"),  # Use same DB or create TEST_DB_NAME
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT"),
    "sslmode": os.getenv("DB_SSL_MODE", "disable"),
}


@pytest.fixture
def db_connection():
    """
    Create a database connection for testing.
    Automatically rolls back any changes after each test.
    """
    conn = psycopg2.connect(**TEST_DB_CONFIG)
    # Start a transaction that will be rolled back
    conn.autocommit = False
    yield conn
    # Rollback any changes made during the test
    conn.rollback()
    conn.close()


@pytest.fixture
def db_cursor(db_connection):
    """
    Create a database cursor for testing.
    """
    cur = db_connection.cursor()
    yield cur
    cur.close()


@pytest.fixture
def app():
    """
    Create Flask app instance for testing.
    """
    from server import app
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    return app


@pytest.fixture
def client(app):
    """
    Create Flask test client.
    """
    return app.test_client()


@pytest.fixture
def authenticated_client(app):
    """
    Create Flask test client with authentication token.
    Creates a test user and authenticates the client.
    """
    from auth.jwt import sign_auth_token
    from werkzeug.security import generate_password_hash
    import psycopg2
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    # Create test user in database
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        sslmode=os.getenv("DB_SSL_MODE", "disable"),
    )
    cursor = conn.cursor()
    
    username = "testuser_auth"
    email = "testuser_auth@example.com"
    password_hash = generate_password_hash("TestPassword123")
    
    try:
        # Check if user already exists
        cursor.execute("SELECT user_id FROM users WHERE username = %s", (username,))
        existing = cursor.fetchone()
        
        if existing:
            user_id = existing[0]
        else:
            # Create test user
            cursor.execute(
                "INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s) RETURNING user_id",
                (username, email, password_hash, False)
            )
            user_id = cursor.fetchone()[0]
            conn.commit()
        
        # Create token for the user
        token = sign_auth_token(user_id, username, False)
        
        # Create a custom client class that automatically adds cookie to requests
        class AuthenticatedTestClient:
            def __init__(self, app_client, token):
                self._client = app_client
                self._token = token
                # Set cookie using Werkzeug's cookie jar
                # Flask test client uses Werkzeug's test client which has a cookie jar
                # set_cookie only takes key and value (no server_name parameter)
                self._client.set_cookie('access_token', self._token)
            
            def _make_request(self, method, *args, **kwargs):
                # Cookie is already set in the client's cookie jar, so it will be sent automatically
                return getattr(self._client, method)(*args, **kwargs)
            
            def get(self, *args, **kwargs):
                return self._make_request('get', *args, **kwargs)
            
            def post(self, *args, **kwargs):
                return self._make_request('post', *args, **kwargs)
            
            def put(self, *args, **kwargs):
                return self._make_request('put', *args, **kwargs)
            
            def delete(self, *args, **kwargs):
                return self._make_request('delete', *args, **kwargs)
            
            def patch(self, *args, **kwargs):
                return self._make_request('patch', *args, **kwargs)
        
        client = app.test_client()
        authenticated_client = AuthenticatedTestClient(client, token)
        
        yield authenticated_client
        
        # Cleanup: delete test user if we created it
        if not existing:
            try:
                cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
                conn.commit()
            except:
                conn.rollback()
    finally:
        cursor.close()
        conn.close()


@pytest.fixture
def sample_region_data():
    """
    Sample region data for testing.
    """
    return {
        "region_name": "Test Region",
        "continent": "Test Continent",
        "currency": "TST"
    }


@pytest.fixture
def sample_manufacturer_data():
    """
    Sample manufacturer data for testing.
    """
    return {
        "manufacturer_name": "Test Manufacturer",
        "founded_year": 2000,
        "num_employees": 1000
    }


@pytest.fixture
def sample_platform_data():
    """
    Sample platform data for testing.
    """
    return {
        "platform_name": "Test Platform",
        "release_year": 2010,
        "generation": 7
    }


@pytest.fixture
def sample_publisher_data():
    """
    Sample publisher data for testing.
    """
    return {
        "publisher_name": "Test Publisher",
        "founded_year": 1990,
        "website": "https://testpublisher.com"
    }


@pytest.fixture
def sample_game_data():
    """
    Sample game data for testing.
    """
    return {
        "title": "Test Game",
        "genre": "Action",
        "release_year": 2020
    }


@pytest.fixture
def sample_sales_data():
    """
    Sample sales data for testing.
    """
    return {
        "na_sales": 1.5,
        "eu_sales": 1.2,
        "jp_sales": 0.8,
        "other_sales": 0.5,
        "global_sales": 4.0
    }

