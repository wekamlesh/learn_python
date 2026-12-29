import unittest

from work import batches


class Challenge(unittest.TestCase):
    def test_example(self):
        rows = iter(range(5))
        groups = iter(batches(rows, 2))
        self.assertEqual(next(groups), [0, 1])
        self.assertEqual(next(rows), 2)
        self.assertEqual(list(batches(iter(range(5)), 2)), [[0, 1], [2, 3], [4]])

    def test_boundaries(self):
        self.assertEqual(list(batches(iter([]), 1)), [])
        with self.assertRaises(ValueError):
            list(batches(iter([]), 0))


if __name__ == "__main__":
    unittest.main()
