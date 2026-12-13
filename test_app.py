
def init_db(database=None):
    database = database or DATABASE
    connection = sqlite3.connect(database)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def get_tasks(database=None):
    database = database or DATABASE
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT id, title FROM tasks ORDER BY id"
    ).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def export_tasks(tasks, json_file=None):
    json_file = json_file or JSON_FILE
    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def load_tasks(json_file=None):
    json_file = json_file or JSON_FILE
    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)
