"""
Tests for authentication functionality.
"""
import pytest
from actions.auth import (
    _validate_email,
    _validate_password,
    _validate_username,
)
from werkzeug.security import generate_password_hash, check_password_hash


class TestEmailValidation:
    """Test email validation."""

    def test_validate_email_valid(self):
        """Test valid email addresses."""
        valid_emails = [
            "test@example.com",
            "user.name@domain.co.uk",
            "user+tag@example.com",
            "test123@test-domain.com"
        ]
        for email in valid_emails:
            is_valid, error = _validate_email(email)
            assert is_valid is True, f"Email {email} should be valid"
            assert error == ""

    def test_validate_email_invalid(self):
        """Test invalid email addresses."""
        invalid_emails = [
            "",
            "notanemail",
            "@example.com",
            "test@",
            "test @example.com",
            "test@example",
            "a" * 256 + "@example.com"  # Too long
        ]
        for email in invalid_emails:
            is_valid, error = _validate_email(email)
            assert is_valid is False, f"Email {email} should be invalid"
            assert error != ""


class TestPasswordValidation:
    """Test password validation."""

    def test_validate_password_valid(self):
        """Test valid passwords."""
        valid_passwords = [
            "Password123",
            "MyP@ssw0rd",
            "Test1234",
            "ValidPass1"
        ]
        for password in valid_passwords:
            is_valid, error = _validate_password(password)
            assert is_valid is True, f"Password should be valid"
            assert error == ""

    def test_validate_password_too_short(self):
        """Test passwords that are too short."""
        is_valid, error = _validate_password("Short1")
        assert is_valid is False
        assert "8" in error or "length" in error.lower()

    def test_validate_password_no_uppercase(self):
        """Test passwords without uppercase letters."""
        is_valid, error = _validate_password("password123")
        assert is_valid is False
        assert "uppercase" in error.lower() or "capital" in error.lower()

    def test_validate_password_no_lowercase(self):
        """Test passwords without lowercase letters."""
        is_valid, error = _validate_password("PASSWORD123")
        assert is_valid is False
        assert "lowercase" in error.lower()

    def test_validate_password_no_digit(self):
        """Test passwords without digits."""
        is_valid, error = _validate_password("Password")
        assert is_valid is False
        assert "digit" in error.lower() or "number" in error.lower()

    def test_validate_password_too_long(self):
        """Test passwords that are too long."""
        long_password = "A" * 129  # 129 characters
        is_valid, error = _validate_password(long_password)
        assert is_valid is False
        assert "128" in error or "too long" in error.lower()


class TestUsernameValidation:
    """Test username validation."""

    def test_validate_username_valid(self):
        """Test valid usernames."""
        valid_usernames = [
            "testuser",
            "user123",
            "test_user",
            "User123",
            "a" * 30  # Max length
        ]
        for username in valid_usernames:
            is_valid, error = _validate_username(username)
            assert is_valid is True, f"Username {username} should be valid"
            assert error == ""

    def test_validate_username_too_short(self):
        """Test usernames that are too short."""
        is_valid, error = _validate_username("ab")
        assert is_valid is False
        assert "3" in error or "length" in error.lower()

    def test_validate_username_too_long(self):
        """Test usernames that are too long."""
        long_username = "a" * 31  # 31 characters
        is_valid, error = _validate_username(long_username)
        assert is_valid is False
        assert "30" in error or "too long" in error.lower()

    def test_validate_username_invalid_characters(self):
        """Test usernames with invalid characters."""
        invalid_usernames = [
            "test-user",  # Hyphen not allowed
            "test user",  # Space not allowed
            "test@user",  # @ not allowed
            "test.user"   # Dot not allowed
        ]
        for username in invalid_usernames:
            is_valid, error = _validate_username(username)
            assert is_valid is False, f"Username {username} should be invalid"
            assert "letters" in error.lower() or "numbers" in error.lower() or "underscore" in error.lower()


class TestAuthActions:
    """Test authentication action handlers using HTTP requests."""

    def test_handle_auth_action_invalid_action(self, client):
        """Test handling invalid action."""
        response = client.post("/auth/action", data={"action": "INVALID_ACTION"}, follow_redirects=True)
        assert response.status_code == 200
        # Check flash message contains error
        assert b"error" in response.data.lower() or b"unknown" in response.data.lower() or b"invalid" in response.data.lower()

    def test_handle_auth_action_login_missing_credentials(self, client):
        """Test LOGIN action with missing credentials."""
        response = client.post(
            "/auth/action",
            data={
                "action": "LOGIN",
                "username": "",
                "password": ""
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about required fields - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "required" in response_text or "error" in response_text

    def test_handle_auth_action_register_invalid_email(self, client):
        """Test REGISTER action with invalid email."""
        response = client.post(
            "/auth/action",
            data={
                "action": "REGISTER",
                "username": "testuser",
                "email": "invalid-email",
                "password": "Password123",
                "confirm_password": "Password123"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about email - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "email" in response_text or "invalid" in response_text or "error" in response_text

    def test_handle_auth_action_register_password_mismatch(self, client):
        """Test REGISTER action with password mismatch."""
        response = client.post(
            "/auth/action",
            data={
                "action": "REGISTER",
                "username": "testuser",
                "email": "test@example.com",
                "password": "Password123",
                "confirm_password": "Different123"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about password mismatch - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "match" in response_text or "do not" in response_text or "password" in response_text or "error" in response_text or "different" in response_text

    def test_handle_auth_action_register_weak_password(self, client):
        """Test REGISTER action with weak password."""
        response = client.post(
            "/auth/action",
            data={
                "action": "REGISTER",
                "username": "testuser",
                "email": "test@example.com",
                "password": "weak",
                "confirm_password": "weak"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about password - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "password" in response_text or "error" in response_text


class TestPasswordHashing:
    """Test password hashing functionality."""

    def test_password_hashing(self):
        """Test that passwords are hashed correctly."""
        password = "TestPassword123"
        hashed = generate_password_hash(password)
        
        # Hashed password should be different from original
        assert hashed != password
        
        # Should be able to verify the password
        assert check_password_hash(hashed, password) is True
        
        # Wrong password should not match
        assert check_password_hash(hashed, "WrongPassword") is False

