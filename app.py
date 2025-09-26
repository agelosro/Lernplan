from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

# --- Datenbank Verbindung ---
def get_plans():
    conn = sqlite3.connect("learning_plans.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, user_goal, plan_json FROM plans")
    rows = cursor.fetchall()
    conn.close()
    return rows

# --- Startseite ---
@app.route("/")
def index():
    plans = get_plans()
    return render_template("index.html", plans=plans)

# --- Render-kompatibler Start ---
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Render gibt den PORT per Env-Variable vor
    app.run(host="0.0.0.0", port=port)
