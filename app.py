from flask import Flask, render_template, request, redirect
import json
from datetime import datetime
import os

app = Flask(__name__)

DATA_FILE = "tasks.json"


# ---------- Utility Functions ----------

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def calculate_priority(importance, days_left, difficulty):
    if days_left <= 0:
        urgency = 10
    else:
        urgency = max(1, 10 - days_left)

    priority = (importance * 2) + urgency - difficulty
    return round(priority, 2)


# ---------- Routes ----------

@app.route("/")
def home():
    tasks = load_tasks()
    tasks = sorted(tasks, key=lambda x: x["priority"], reverse=True)
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    name = request.form["name"]
    importance = int(request.form["importance"])
    difficulty = int(request.form["difficulty"])
    deadline = request.form["deadline"]

    today = datetime.today()
    days_left = (datetime.strptime(deadline, "%Y-%m-%d") - today).days

    priority = calculate_priority(importance, days_left, difficulty)

    task = {
        "name": name,
        "importance": importance,
        "difficulty": difficulty,
        "deadline": deadline,
        "priority": priority,
        "completed": False
    }

    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)

    return redirect("/")


@app.route("/complete/<int:index>", methods=["POST"])
def complete_task(index):
    tasks = load_tasks()

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)

    return redirect("/")


@app.route("/delete/<int:index>", methods=["POST"])
def delete_task(index):
    tasks = load_tasks()

    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)

    return redirect("/")


# ---------- Run ----------

if __name__ == "__main__":
    app.run(debug=True)
