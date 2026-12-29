"""Rehearse a task update in a fresh database for each run."""
import argparse
import sqlite3
from contextlib import closing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("finish", type=int, help="ID to mark complete")
    task_id = parser.parse_args().finish
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER DEFAULT 0)")
        db.executemany("INSERT INTO tasks(title) VALUES (?)", [("Read",), ("Build",)])
        changed = db.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
        print(f"Updated: {changed.rowcount}")
        for key, title, done in db.execute("SELECT id, title, done FROM tasks ORDER BY id"):
            print(key, title, "done" if done else "pending")


if __name__ == "__main__":
    main()
