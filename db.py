"""Доступ к таблице заявок."""
import os
import sqlite3

from flask import g

FIELDS = ["author", "room", "device", "priority", "status", "description"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    author TEXT NOT NULL,
    room TEXT NOT NULL,
    device TEXT NOT NULL,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    description TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
)
"""


def connect():
    if "db" not in g:
        g.db = sqlite3.connect(os.environ.get("DB_PATH", "requests.db"))
        g.db.row_factory = sqlite3.Row
        g.db.execute(SCHEMA)
    return g.db


def close(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
