from flask import url_for
from werkzeug.security import check_password_hash, generate_password_hash

from config.db import get_db
from auth.jwt import sign_auth_token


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

            if not identifier or not password:
                return {
                    "status": "error",
                    "message": "Username/email and password are required.",
                    "redirect": url_for("auth.auth_login"),
                    "token": None
                }

            user = _get_user_by_identifier(identifier)
            if not user:
                return {
                    "status": "error",
                    "message": "Invalid credentials.",
                    "redirect": url_for("auth.auth_login"),
                    "token": None
                }

            user_id, username, email, password_hash, is_admin = user
            if not check_password_hash(password_hash, password):
                return {
                    "status": "error",
                    "message": "Invalid credentials.",
                    "redirect": url_for("auth.auth_login"),
                    "token": None
                }

            token = sign_auth_token(user_id, username, is_admin)
            return {
                "status": "success",
                "message": f"Welcome back, {username}!",
                "redirect": url_for("home_page"),
                "token": token
            }

        case "REGISTER":
            username = (form.get("username") or "").strip()
            email = (form.get("email") or "").strip()
            password = (form.get("password") or "").strip()

            if not username or not email or not password:
                return {
                    "status": "error",
                    "message": "Username, email, and password are required.",
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

            hashed = generate_password_hash(password)

            db = get_db()
            cur = db.cursor()
            try:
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
                cur.close()
                return {
                    "status": "error",
                    "message": f"Could not register user: {str(e)}",
                    "redirect": url_for("auth.auth_register"),
                    "token": None
                }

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
