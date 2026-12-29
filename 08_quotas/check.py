import unittest

from work import page_count


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(page_count(23), 3)

    def test_case_2(self):
        self.assertEqual(page_count(20, 10), 2)

    def test_case_3(self):
        self.assertEqual(page_count(0), 0)

    def test_case_4(self):
        with self.assertRaises(ValueError) as caught:
            page_count(1, 0)

    def test_case_5(self):
        with self.assertRaises(ValueError) as caught:
            page_count(-1)

    def test_case_6(self):
        self.assertEqual(page_count(5, 2), 3)


if __name__ == "__main__":
    unittest.main()
