import unittest

from work import totals


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(totals([("food", 120), ("bus", 40), ("food", 80)]), {"food": 200, "bus": 40})

    def test_edge_case(self):
        self.assertEqual(totals([("bus", 40), ("bus", -10)]), {"bus": 30})

    def test_variation(self):
        self.assertEqual(totals([]), {})


if __name__ == "__main__":
    unittest.main()
