import os
from datetime import datetime

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, g

from auth.middleware import auth_middleware
from auth.jwt import verify_auth_token
from config.db import get_db
from routes.auth import auth_bp
from routes.games import games_bp
from routes.manufacturers import manufacturers_bp
from routes.platforms import platforms_bp
from routes.publishers import publishers_bp
from routes.regions import regions_bp
from routes.sales import sales_bp
from repositories.stats_repo import (
    get_total_games_count,
    get_total_global_sales,
    get_top_platform_by_sales,
    get_top_games_by_sales,
    get_platform_sales_percentage
)


load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev-secret")

# Register auth middleware
app.before_request(auth_middleware)


@app.context_processor
def inject_user():
    """Inject current user info into all templates."""
    # Check if user is already set by middleware (for protected routes)
    if hasattr(g, 'current_user') and g.current_user:
        return {'current_user': g.current_user}

    # For public routes or when middleware didn't set it, check token from cookie
    token = request.cookies.get("access_token")
    if token:
        try:
            payload = verify_auth_token(token)
            current_user = {
                "user_id": payload.get("sub"),
                "username": payload.get("username"),
                "is_admin": payload.get("is_admin", False),
            }
            return {'current_user': current_user}
        except Exception as e:
            # Token invalid or expired - log for debugging
            print(f"Token verification failed in context processor: {e}")
            return {'current_user': None}

    return {'current_user': None}


def test_db_connection():
    with app.app_context():
        try:
            db = get_db()
            cur = db.cursor()
            cur.execute("SELECT 1;")
            cur.fetchone()
            cur.close()
            print("Database connection successful.")
        except Exception as e:
            print("Database connection failed:", e)


test_db_connection()


@app.route("/healthcheck", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "datetime": datetime.now().isoformat()}), 200


@app.route("/debug/user", methods=["GET"])
def debug_user():
    """Debug endpoint to check user authentication status."""
    token = request.cookies.get("access_token")
    has_g_user = hasattr(g, 'current_user')
    g_user = g.current_user if has_g_user else None

    debug_info = {
        "has_token": token is not None,
        "token_length": len(token) if token else 0,
        "has_g_current_user": has_g_user,
        "g_current_user": g_user,
    }

    if token:
        try:
            payload = verify_auth_token(token)
            debug_info["token_valid"] = True
            debug_info["token_payload"] = {
                "user_id": payload.get("sub"),
                "username": payload.get("username"),
                "is_admin": payload.get("is_admin", False),
            }
        except Exception as e:
            debug_info["token_valid"] = False
            debug_info["token_error"] = str(e)

    return jsonify(debug_info), 200


@app.route("/", methods=["GET"])
def home_page():
    total_games = get_total_games_count()
    total_sales = get_total_global_sales()
    top_platform = get_top_platform_by_sales()
    top_games = get_top_games_by_sales(5)
    platform_percentage = get_platform_sales_percentage()

    return (
        render_template(
            "home_page.html",
            day=datetime.today().strftime("%A"),
            active_page="home",
            total_games=total_games,
            total_sales=total_sales,
            top_platform=top_platform,
            top_games=top_games,
            platform_percentage=platform_percentage,
        ),
        200,
    )


app.register_blueprint(games_bp)
app.register_blueprint(manufacturers_bp)
app.register_blueprint(platforms_bp)
app.register_blueprint(publishers_bp)
app.register_blueprint(regions_bp)
app.register_blueprint(sales_bp)
app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(host="localhost", port=8080, debug=True)
