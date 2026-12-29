import unittest

from work import invoice


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(invoice(["0.005", "0.005"]), "0.01")

    def test_case_2(self):
        self.assertEqual(invoice([]), "0.00")

    def test_case_3(self):
        self.assertEqual(invoice(["2.345"]), "2.34")

    def test_case_4(self):
        self.assertEqual(invoice(["-1.235"]), "-1.24")


if __name__ == "__main__":
    unittest.main()
