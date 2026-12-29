import unittest

from work import shipping


class Rate:
    def __init__(self, rate):
        self.rate = rate

    def quote(self, units):
        return self.rate * units


class Flat:
    def quote(self, units):
        return 7


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(shipping(4, Rate(3)), 12)

    def test_case_2(self):
        self.assertEqual(shipping(0, Flat()), 7)

    def test_case_3(self):
        with self.assertRaises(ValueError) as caught:
            shipping(-1, Flat())

    def test_case_4(self):
        self.assertEqual(shipping(2, Flat()), 7)


if __name__ == "__main__":
    unittest.main()
