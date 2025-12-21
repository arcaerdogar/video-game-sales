import os
from flask import Blueprint, flash, jsonify, make_response, redirect, render_template, request, url_for
from actions.auth import handle_auth_action
from auth.jwt import _exp_hours, verify_auth_token
import jwt

auth_bp = Blueprint("auth", __name__)


def _cookie_settings():
    secure = os.getenv("COOKIE_SECURE", "false").lower() == "true"
    return {
        "httponly": True,
        "secure": secure,
        "samesite": "Lax",
        "path": "/",
        "max_age": _exp_hours() * 3600,
    }


@auth_bp.route("/login", methods=["GET"])
def auth_login():
    next_url = request.args.get("next")
    return render_template("auth/login.html", next_url=next_url)


@auth_bp.route("/register", methods=["GET"])
def auth_register():
    return render_template("auth/register.html")


@auth_bp.route("/auth/action", methods=["POST"])
def auth_action_handler():
    result = handle_auth_action(request.form)
    
    # Set cookie if token provided (login/register success)
    resp = make_response(redirect(result["redirect"]))
    if result.get("token") is not None:
        if result["token"] == "":
            # Logout - clear cookie
            resp.set_cookie("access_token", "", expires=0, **_cookie_settings())
        else:
            # Login/Register - set cookie
            resp.set_cookie("access_token", result["token"], **_cookie_settings())
    
    flash(result["message"], result["status"])
    return resp


@auth_bp.route("/me", methods=["GET"])
def me():
    token = request.cookies.get("access_token")
    if not token:
        return jsonify({"error": "unauthorized"}), 401

    try:
        payload = verify_auth_token(token)
        return jsonify(
            {
                "user_id": payload.get("sub"),
                "username": payload.get("username"),
                "is_admin": payload.get("is_admin"),
            }
        )
    except Exception as e:
        

        if isinstance(e, jwt.ExpiredSignatureError):
            return jsonify({"error": "token expired"}), 401
        if isinstance(e, jwt.InvalidTokenError):
            return jsonify({"error": "invalid token"}), 401
        return jsonify({"error": "unauthorized"}), 401
    