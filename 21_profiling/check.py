import unittest

from work import slowest


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(slowest(iter([2, 9, 9, 1]), 2), [9, 9])

    def test_case_2(self):
        self.assertEqual(slowest(iter([]), 3), [])

    def test_case_3(self):
        self.assertEqual(slowest(iter([3]), 0), [])

    def test_case_4(self):
        with self.assertRaises(ValueError) as caught:
            slowest(iter([1]), -1)

    def test_case_5(self):
        self.assertEqual(slowest(iter([1, 4]), 4), [4, 1])


if __name__ == "__main__":
    unittest.main()
