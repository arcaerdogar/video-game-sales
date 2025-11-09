from flask import Flask, jsonify, render_template
from datetime import datetime

from config.db import get_db, init_db

app = Flask(__name__)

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
    return render_template("home_page.html", day = datetime.today().strftime("%A")), 200

with app.app_context():
    try:
        init_db()
        print("Database initialized successfully.")
    except Exception as e:
        print("Database initialization failed:", e)

app.run(host="localhost", port=8080, debug=True)