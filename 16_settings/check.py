import unittest

from work import settings


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(settings({}), (8000, False))

    def test_case_2(self):
        self.assertEqual(
            settings({"DEBUG": "TRUE", "PORT": "9000", "TOKEN": "demo"}), (9000, True)
        )

    def test_case_3(self):
        with self.assertRaises(ValueError) as caught:
            settings({"PORT": "0"})

    def test_case_4(self):
        with self.assertRaises(ValueError) as caught:
            settings({"DEBUG": "maybe"})

    def test_case_5(self):
        with self.assertRaises(ValueError) as caught:
            settings({"PORT": "65536"})


if __name__ == "__main__":
    unittest.main()
