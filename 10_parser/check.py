import unittest

from work import status


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(status("GET 204"), 204)

    def test_case_2(self):
        self.assertEqual(status("PATCH 599"), 599)

    def test_case_3(self):
        with self.assertRaises(ValueError) as caught:
            status("GET 600")

    def test_case_4(self):
        with self.assertRaises(ValueError) as caught:
            status("get 200")

    def test_case_5(self):
        with self.assertRaises(ValueError) as caught:
            status("GET 200 extra")

    def test_case_6(self):
        with self.assertRaises(ValueError) as caught:
            status("GET 099")


if __name__ == "__main__":
    unittest.main()
