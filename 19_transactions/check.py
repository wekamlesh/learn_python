import unittest
import sqlite3

from work import transfer


class Challenge(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute(
            "CREATE TABLE accounts(id INTEGER PRIMARY KEY, balance INTEGER)"
        )
        self.db.executemany("INSERT INTO accounts VALUES (?,?)", [(1, 9), (2, 1)])
        self.db.commit()

    def balances(self):
        return list(self.db.execute("SELECT balance FROM accounts ORDER BY id"))

    def test_example(self):
        transfer(self.db, 4)
        self.assertEqual(self.balances(), [(5,), (5,)])
        self.assertFalse(self.db.in_transaction)

    def test_invalid(self):
        for amount in (0, -2, 10):
            with self.assertRaises(ValueError):
                transfer(self.db, amount)
            self.assertEqual(self.balances(), [(9,), (1,)])

    def test_rollback(self):
        self.db.execute("DELETE FROM accounts WHERE id=2")
        self.db.commit()
        with self.assertRaises(ValueError):
            transfer(self.db, 2)
        self.assertEqual(self.balances(), [(9,)])


if __name__ == "__main__":
    unittest.main()
