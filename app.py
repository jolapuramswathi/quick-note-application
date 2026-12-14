from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"
app = Flask(__name__)


@contextmanager
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object containing a note."}), 400

    note_text = data.get("text")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    note_text = note_text.strip()
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    with get_db_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text, created_at),
        )
        note_id = cursor.lastrowid

    return jsonify({"id": note_id, "text": note_text, "created_at": created_at}), 201


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
else:
    # Also initialize the database when the app is imported by a WSGI server/tests.
    init_db()
