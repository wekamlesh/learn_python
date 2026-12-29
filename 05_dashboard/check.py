import pandas as pd
import unittest

from work import chart


def frame(categories, amounts):
    return pd.DataFrame({"category": categories, "amount": amounts})


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(chart(frame(["food", "bus", "bus"], [3, 2, 2])), "bus ####\nfood ###")

    def test_edge_case(self):
        self.assertEqual(chart(frame([], [])), "")

    def test_variation(self):
        self.assertEqual(chart(frame(["tea"], [1])), "tea #")


if __name__ == "__main__":
    unittest.main()
