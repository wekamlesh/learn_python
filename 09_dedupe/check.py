import unittest

from work import unique


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(unique(["b", "a", "b"]), ["b", "a"])

    def test_case_2(self):
        self.assertEqual(unique([]), [])

    def test_case_3(self):
        self.assertEqual(unique(["A", "a"]), ["A", "a"])

    def test_case_4(self):
        self.assertEqual(unique(["q", "q", "q"]), ["q"])


if __name__ == "__main__":
    unittest.main()
