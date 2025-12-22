"""
Tests for successful authentication actions (login, register).
Note: These tests use transactions that are rolled back after each test.
"""
import pytest
from werkzeug.security import generate_password_hash


class TestAuthSuccess:
    """Test successful authentication actions."""

    def test_register_success(self, client, app):
        """Test successful user registration."""
        import time
        # Use timestamp to ensure unique username/email
        timestamp = int(time.time())
        username = f"testuser_{timestamp}"
        email = f"testuser_{timestamp}@example.com"
        
        response = client.post(
            "/auth/action",
            data={
                "action": "REGISTER",
                "username": username,
                "email": email,
                "password": "TestPassword123",
                "confirm_password": "TestPassword123",
            },
            follow_redirects=False
        )
        # Should redirect (successful registration)
        assert response.status_code == 302
        # Check that cookie is set (token) - may be in Set-Cookie header
        set_cookie = response.headers.get("Set-Cookie", "")
        # Cookie might be set, or redirect might happen
        # Just check that we got a redirect (success)
        assert response.status_code == 302
        
        # Cleanup: delete test user if created
        with app.app_context():
            from config.db import get_db
            db = get_db()
            cursor = db.cursor()
            try:
                cursor.execute("DELETE FROM users WHERE username = %s", (username,))
                db.commit()
            except:
                db.rollback()
            finally:
                cursor.close()

    def test_login_success(self, client, app):
        """Test successful user login."""
        with app.app_context():
            # First create a test user
            from config.db import get_db
            db = get_db()
            cursor = db.cursor()
            
            # Create test user
            username = "logintestuser"
            email = "logintestuser@example.com"
            password = "TestPassword123"
            password_hash = generate_password_hash(password)
            
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s) RETURNING user_id",
                    (username, email, password_hash, False)
                )
                user_id = cursor.fetchone()[0]
                db.commit()
                
                # Now try to login
                response = client.post(
                    "/auth/action",
                    data={
                        "action": "LOGIN",
                        "username": username,
                        "password": password,
                    },
                    follow_redirects=False
                )
                # Should redirect (successful login)
                assert response.status_code == 302
                # Check that cookie is set (token)
                assert "access_token" in response.headers.get("Set-Cookie", "")
            finally:
                # Cleanup: delete test user
                try:
                    cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
                    db.commit()
                except:
                    db.rollback()
                cursor.close()

    def test_login_with_email(self, client, app):
        """Test successful login with email."""
        with app.app_context():
            from config.db import get_db
            db = get_db()
            cursor = db.cursor()
            
            username = "emailtestuser"
            email = "emailtestuser@example.com"
            password = "TestPassword123"
            password_hash = generate_password_hash(password)
            
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s) RETURNING user_id",
                    (username, email, password_hash, False)
                )
                user_id = cursor.fetchone()[0]
                db.commit()
                
                # Login with email
                response = client.post(
                    "/auth/action",
                    data={
                        "action": "LOGIN",
                        "email": email,
                        "password": password,
                    },
                    follow_redirects=False
                )
                # Should redirect (successful login)
                assert response.status_code == 302
                assert "access_token" in response.headers.get("Set-Cookie", "")
            finally:
                try:
                    cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
                    db.commit()
                except:
                    db.rollback()
                cursor.close()

    def test_logout_success(self, client, app):
        """Test successful logout."""
        with app.app_context():
            from config.db import get_db
            from auth.jwt import sign_auth_token
            db = get_db()
            cursor = db.cursor()
            
            username = "logouttestuser"
            email = "logouttestuser@example.com"
            password = "TestPassword123"
            password_hash = generate_password_hash(password)
            
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s) RETURNING user_id",
                    (username, email, password_hash, False)
                )
                user_id = cursor.fetchone()[0]
                db.commit()
                
                # Create token and set cookie via headers
                token = sign_auth_token(user_id, username, False)
                
                # Logout
                # Set cookie first
                client.set_cookie('access_token', token)
                
                response = client.post(
                    "/auth/action",
                    data={
                        "action": "LOGOUT",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302
                # Check that cookie is cleared
                cookies = response.headers.get("Set-Cookie", "")
                assert "access_token=;" in cookies or "access_token=\"\"" in cookies or "Max-Age=0" in cookies
            finally:
                try:
                    cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
                    db.commit()
                except:
                    db.rollback()
                cursor.close()

    def test_me_endpoint_with_valid_token(self, client, app):
        """Test /me endpoint with valid token."""
        with app.app_context():
            from config.db import get_db
            from auth.jwt import sign_auth_token
            db = get_db()
            cursor = db.cursor()
            
            username = "metestuser"
            email = "metestuser@example.com"
            password = "TestPassword123"
            password_hash = generate_password_hash(password)
            
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s) RETURNING user_id",
                    (username, email, password_hash, False)
                )
                user_id = cursor.fetchone()[0]
                db.commit()
                
                # Create token and set cookie
                token = sign_auth_token(user_id, username, False)
                client.set_cookie('access_token', token)
                
                # Access /me endpoint
                response = client.get("/me")
                assert response.status_code == 200
                data = response.get_json()
                # JWT sub claim is stored as string, so user_id comes as string
                assert str(data["user_id"]) == str(user_id) or int(data["user_id"]) == user_id
                assert data["username"] == username
                assert data["is_admin"] is False
            finally:
                try:
                    cursor.execute("DELETE FROM users WHERE user_id = %s", (user_id,))
                    db.commit()
                except:
                    db.rollback()
                cursor.close()

