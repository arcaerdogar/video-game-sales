from flask import Flask, jsonify, render_template, request, Blueprint, redirect
from datetime import datetime

from config.db import get_db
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


app = Flask(__name__)
app.secret_key = "sfkmglk"

# Geçici auth blueprint
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/auth/login", methods=["GET"])
def login():
    return render_template("auth/login.html", active_page="auth"), 200


@auth_bp.route("/auth/register", methods=["GET"])
def register():
    return render_template("auth/register.html", active_page="auth"), 200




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


# Context processor - Tüm template'lere otomatik olarak current_user geçirir
@app.context_processor
def inject_user():
    # TODO: Backend'de session'dan current_user alınacak
    # from flask import session
    # current_user = session.get('user') if 'user' in session else None
    return dict(current_user=None)  # Şimdilik None, backend eklendiğinde session'dan alınacak


@app.route("/healthcheck", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "datetime": datetime.now().isoformat()}), 200


@app.route("/", methods=["GET"])
def home_page():
    total_games = get_total_games_count()
    total_sales = get_total_global_sales()
    top_platform = get_top_platform_by_sales()
    top_games = get_top_games_by_sales(5)
    platform_percentage = get_platform_sales_percentage()
    
    # TODO: Backend'de session'dan current_user alınacak
    # current_user = session.get('user') if 'user' in session else None
    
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
app.register_blueprint(auth_bp)  # Geçici auth routes

if __name__ == "__main__":
    app.run(host="localhost", port=8080, debug=True)
