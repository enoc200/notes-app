from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")


def get_db_path() -> Path:
    configured = os.environ.get("DATABASE_PATH")
    if configured:
        return Path(configured)
    return Path(app.instance_path) / "notes.db"


def get_connection() -> sqlite3.Connection:
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def fetch_notes(connection: sqlite3.Connection, query: str):
    normalized_query = " ".join(query.split())

    if not normalized_query:
        return connection.execute(
            """
            SELECT id, content, created_at
            FROM notes
            ORDER BY created_at DESC, id DESC
            """
        ).fetchall()

    clauses = []
    params = []
    for term in normalized_query.split(" "):
        if not term:
            continue
        clauses.append("LOWER(content) LIKE ?")
        params.append(f"%{term.lower()}%")

    sql = f"""
        SELECT id, content, created_at
        FROM notes
        WHERE {' AND '.join(clauses)}
        ORDER BY created_at DESC, id DESC
    """

    return connection.execute(sql, params).fetchall()


@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "").strip()

    with get_connection() as connection:
        notes = fetch_notes(connection, query)
        total_notes = connection.execute("SELECT COUNT(*) FROM notes").fetchone()[0]

    return render_template(
        "index.html",
        notes=notes,
        query=query,
        total_notes=total_notes,
    )


@app.route("/notes", methods=["POST"])
def add_note():
    content = request.form.get("content", "").strip()

    if not content:
        flash("Write something before saving the note.")
        return redirect(url_for("index"))

    with get_connection() as connection:
        connection.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,),
        )

    flash("Note saved.")
    return redirect(url_for("index"))


@app.route("/notes/<int:note_id>/delete", methods=["POST"])
def delete_note(note_id: int):
    with get_connection() as connection:
        connection.execute("DELETE FROM notes WHERE id = ?", (note_id,))

    flash("Note deleted.")
    return redirect(url_for("index"))


init_db()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=True)
