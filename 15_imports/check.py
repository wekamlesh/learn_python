import unittest

from work import quantity


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(quantity("item,qty\npen,3\nbook,2"), 5)

    def test_case_2(self):
        self.assertEqual(quantity("qty\n"), 0)

    def test_case_3(self):
        with self.assertRaises(ValueError) as caught:
            quantity("item\npen")

    def test_case_4(self):
        with self.assertRaises(ValueError) as caught:
            quantity("qty\n-1")

    def test_case_5(self):
        self.assertEqual(quantity('item,qty\n"a,b",2'), 2)

    def test_case_6(self):
        with self.assertRaises(ValueError) as caught:
            quantity("qty\ninvalid")


if __name__ == "__main__":
    unittest.main()
