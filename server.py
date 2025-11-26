from flask import Flask, jsonify, render_template, request
from datetime import datetime

from config.db import get_db
from routes.games import games_bp
from routes.manufacturers import manufacturers_bp
from routes.platforms import platforms_bp
from routes.publishers import publishers_bp
from routes.regions import regions_bp
from routes.sales import sales_bp


app = Flask(__name__)
app.secret_key = "sfkmglk"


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


@app.route("/", methods=["GET"])
def home_page():
    return (
        render_template(
            "home_page.html",
            day=datetime.today().strftime("%A"),
            active_page="home",
        ),
        200,
    )


# Geçici route - Yeni oyun ekleme sayfası
@app.route("/games/new", methods=["GET"])
def games_new():
    return render_template("games/game_form.html", active_page="games"), 200


# Geçici route - Oyun düzenleme sayfası
@app.route("/games/edit", methods=["GET"])
def games_edit():
    from repositories.game_repo import get_game_with_details_by_id
    from repositories.platform_repo import get_all_platforms
    from repositories.publishers_repo import get_all_publishers
    
    game_id = request.args.get("id")
    game = None
    if game_id:
        try:
            game = get_game_with_details_by_id(int(game_id))
        except (ValueError, TypeError):
            pass
    
    platforms = get_all_platforms()
    publishers = get_all_publishers()
    
    return render_template("games/game_edit.html", game=game, platforms=platforms, publishers=publishers, active_page="games"), 200


# Register blueprints
app.register_blueprint(games_bp)
app.register_blueprint(manufacturers_bp)
app.register_blueprint(platforms_bp)
app.register_blueprint(publishers_bp)
app.register_blueprint(regions_bp)
app.register_blueprint(sales_bp)

if __name__ == "__main__":
    app.run(host="localhost", port=8080, debug=True)
