import re
from urllib.parse import urlparse
from flask import url_for
from werkzeug.security import check_password_hash, generate_password_hash

from config.db import get_db
from auth.jwt import sign_auth_token


def _validate_email(email: str) -> tuple[bool, str]:
    """
    Validate email format.
    Returns: (is_valid, error_message)
    """
    if not email:
        return False, "Email is required."
    
    # Basic email regex pattern
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(email_pattern, email):
        return False, "Please enter a valid email address."
    
    # Check length
    if len(email) > 255:
        return False, "Email address is too long (maximum 255 characters)."
    
    return True, ""


def _validate_password(password: str) -> tuple[bool, str]:
    """
    Validate password strength.
    Requirements:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one number
    Returns: (is_valid, error_message)
    """
    if not password:
        return False, "Password is required."
    
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    
    if len(password) > 128:
        return False, "Password is too long (maximum 128 characters)."
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter."
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter."
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number."
    
    return True, ""


def _validate_username(username: str) -> tuple[bool, str]:
    """
    Validate username.
    Requirements:
    - 3-30 characters
    - Alphanumeric and underscore only
    Returns: (is_valid, error_message)
    """
    if not username:
        return False, "Username is required."
    
    if len(username) < 3:
        return False, "Username must be at least 3 characters long."
    
    if len(username) > 30:
        return False, "Username is too long (maximum 30 characters)."
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username can only contain letters, numbers, and underscores."
    
    return True, ""


def _get_user_by_identifier(identifier: str):
    db = get_db()
    cur = db.cursor()
    cur.execute(
        """
        SELECT user_id, username, email, password_hash, is_admin
        FROM users
        WHERE username = %s OR email = %s
        LIMIT 1
        """,
        (identifier, identifier),
    )
    row = cur.fetchone()
    cur.close()
    return row


def handle_auth_action(form):
    action = form.get("action")

    match action:
        case "LOGIN":
            identifier = (form.get("username") or form.get("email") or "").strip()
            password = (form.get("password") or "").strip()
            next_url = form.get("next", "").strip()

            if not identifier or not password:
                redirect_url = url_for("auth.auth_login")
                if next_url:
                    redirect_url = f"{redirect_url}?next={next_url}"
                return {
                    "status": "error",
                    "message": "Username/email and password are required.",
                    "redirect": redirect_url,
                    "token": None
                }

            # If identifier looks like an email, validate it
            if "@" in identifier:
                is_valid, error_msg = _validate_email(identifier)
                if not is_valid:
                    redirect_url = url_for("auth.auth_login")
                    if next_url:
                        redirect_url = f"{redirect_url}?next={next_url}"
                    return {
                        "status": "error",
                        "message": error_msg,
                        "redirect": redirect_url,
                        "token": None
                    }

            user = _get_user_by_identifier(identifier)
            if not user:
                redirect_url = url_for("auth.auth_login")
                if next_url:
                    redirect_url = f"{redirect_url}?next={next_url}"
                return {
                    "status": "error",
                    "message": "Invalid credentials.",
                    "redirect": redirect_url,
                    "token": None
                }

            user_id, username, email, password_hash, is_admin = user
            if not check_password_hash(password_hash, password):
                redirect_url = url_for("auth.auth_login")
                if next_url:
                    redirect_url = f"{redirect_url}?next={next_url}"
                return {
                    "status": "error",
                    "message": "Invalid credentials.",
                    "redirect": redirect_url,
                    "token": None
                }

            token = sign_auth_token(user_id, username, is_admin)
            
            # Redirect to next URL if provided and safe, otherwise home page
            if next_url:
                # Security check: only allow relative URLs (starting with /)
                # Prevent open redirect vulnerabilities
                parsed = urlparse(next_url)
                if parsed.netloc:  # Has domain (external URL) - not allowed
                    redirect_url = url_for("home_page")
                elif next_url.startswith("/"):
                    redirect_url = next_url
                else:
                    redirect_url = url_for("home_page")
            else:
                redirect_url = url_for("home_page")
            
            return {
                "status": "success",
                "message": f"Welcome back, {username}!",
                "redirect": redirect_url,
                "token": token
            }

        case "REGISTER":
            username = (form.get("username") or "").strip()
            email = (form.get("email") or "").strip()
            password = (form.get("password") or "").strip()
            confirm_password = (form.get("confirm_password") or "").strip()

            # Validate username
            is_valid, error_msg = _validate_username(username)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

            # Validate email
            is_valid, error_msg = _validate_email(email)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

            # Validate password
            is_valid, error_msg = _validate_password(password)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

            # Check password confirmation
            if password != confirm_password:
                return {
                    "status": "error",
                    "message": "Passwords do not match.",
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

            hashed = generate_password_hash(password)

            # Transaction: Check for duplicates and insert user atomically
            db = get_db()
            cur = db.cursor()
            try:
                # Check if username or email already exists
                cur.execute(
                    """
                    SELECT user_id FROM users
                    WHERE username = %s OR email = %s
                    LIMIT 1
                    """,
                    (username, email),
                )
                existing_user = cur.fetchone()
                
                if existing_user:
                    db.rollback()
                    return {
                        "status": "error",
                        "message": "Username or email already exists.",
                        "redirect": url_for("auth.auth_register"),
                        "token": None
                    }
                
                # Insert new user
                cur.execute(
                    """
                    INSERT INTO users (username, email, password_hash)
                    VALUES (%s, %s, %s)
                    RETURNING user_id, is_admin
                    """,
                    (username, email, hashed),
                )
                user_id, is_admin = cur.fetchone()
                db.commit()
            except Exception as e:
                db.rollback()
                # Check if it's a unique constraint violation
                error_str = str(e).lower()
                if "unique" in error_str or "duplicate" in error_str:
                    return {
                        "status": "error",
                        "message": "Username or email already exists.",
                        "redirect": url_for("auth.auth_register"),
                        "token": None
                    }
                return {
                    "status": "error",
                    "message": f"Could not register user: {str(e)}",
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }
            finally:
                cur.close()

            token = sign_auth_token(user_id, username, is_admin)
            return {
                "status": "success",
                "message": f"Welcome, {username}! Your account has been created.",
                "redirect": url_for("home_page"),
                "token": token
            }

        case "LOGOUT":
            return {
                "status": "success",
                "message": "You have been logged out.",
                "redirect": url_for("auth.auth_login"),
                "token": ""
            }

        case _:
            return {
                "status": "error",
                "message": "Unknown action.",
                "redirect": url_for("auth.auth_login"),
                "token": None
            }