from flask import Flask, render_template
import sqlite3
import json

app = Flask(__name__)

def get_plans():
    conn = sqlite3.connect("learning_plans.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user_goal, plan_json FROM plans")
    rows = cursor.fetchall()
    plans = []
    for goal, plan_json in rows:
        try:
            plan = json.loads(plan_json)
        except:
            plan = None
        plans.append({"goal": goal, "plan": plan})
    conn.close()
    return plans

@app.route("/")
def index():
    plans = get_plans()
    return render_template("index.html", plans=plans)

if __name__ == "__main__":
    app.run(debug=True)
