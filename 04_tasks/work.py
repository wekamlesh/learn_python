import sqlite3


def pending(db: sqlite3.Connection) -> list[str]:
    """Query the provided `tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER)` table."""
    raise NotImplementedError("Try the first challenge in README.md")
