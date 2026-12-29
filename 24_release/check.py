import unittest

from work import promote


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(promote({}), False)

    def test_case_2(self):
        self.assertEqual(promote({"tests": True, "build": True}), False)

    def test_case_3(self):
        self.assertEqual(promote({"build": True, "tests": True, "smoke": True}), True)

    def test_case_4(self):
        self.assertEqual(promote({"build": True, "tests": True, "smoke": False}), False)

    def test_case_5(self):
        self.assertEqual(promote({"build": 1, "tests": True, "smoke": True}), False)


if __name__ == "__main__":
    unittest.main()
