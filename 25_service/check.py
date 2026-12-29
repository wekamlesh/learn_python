import unittest

from work import classify


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(classify(None, "Read"), 201)

    def test_case_2(self):
        self.assertEqual(classify("Read", "Read"), 200)

    def test_case_3(self):
        self.assertEqual(classify("Read", "read"), 409)

    def test_case_4(self):
        self.assertEqual(classify("", "Go"), 409)


if __name__ == "__main__":
    unittest.main()
