"""Atomic transfers experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 1 or 2")
    args = parser.parse_args()
    import sqlite3
    from contextlib import closing

    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE jobs(id INTEGER PRIMARY KEY)")
        try:
            with db:
                db.execute("INSERT INTO jobs VALUES (1)")
                db.execute("INSERT INTO jobs VALUES (?)", (int(args.value),))
        except sqlite3.IntegrityError:
            print("rolled back")
        print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])


if __name__ == "__main__":
    main()
