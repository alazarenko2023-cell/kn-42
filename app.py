
import json
import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "tasks.db"
JSON_FILE = BASE_DIR / "tasks.json"


def init_db(database=DATABASE):
    connection = sqlite3.connect(database)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def get_tasks(database=DATABASE):
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT id, title FROM tasks ORDER BY id"
    ).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def export_tasks(tasks, json_file=JSON_FILE):
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def load_tasks(json_file=JSON_FILE):
    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)


@app.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = get_tasks()
    return jsonify(tasks), 200


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not data or not isinstance(data.get("title"), str) or not data["title"].strip():
        return jsonify({"error": "Поле title є обов'язковим"}), 400

    title = data["title"].strip()

    connection = sqlite3.connect(DATABASE)
    cursor = connection.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )
    task_id = cursor.lastrowid
    connection.commit()
    connection.close()

    tasks = get_tasks()
    export_tasks(tasks)

    return jsonify({"id": task_id, "title": title}), 201


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        return jsonify({"error": "Завдання не знайдено"}), 404

    export_tasks(get_tasks())

    return jsonify({"message": "Завдання видалено"}), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
