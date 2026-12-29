import sqlite3
import unittest

from work import pending


class Challenge(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER)")
        self.db.executemany("INSERT INTO tasks VALUES (?, ?, ?)", [
            (3, "Build", 0), (2, "Plan", 1), (1, "Read", 0)
        ])

    def empty(self):
        self.db.execute("DELETE FROM tasks")
        return self.db

    def finish_first(self):
        self.db.execute("UPDATE tasks SET done = 1 WHERE id = 1")
        return self.db

    def test_example(self):
        self.assertEqual(pending(self.db), ["Read", "Build"])

    def test_edge_case(self):
        self.assertEqual(pending(self.empty()), [])

    def test_variation(self):
        self.assertEqual(pending(self.finish_first()), ["Build"])


if __name__ == "__main__":
    unittest.main()
