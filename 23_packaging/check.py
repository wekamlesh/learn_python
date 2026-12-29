import unittest

from work import arguments


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(arguments(["report"]), ("report", False))

    def test_case_2(self):
        self.assertEqual(arguments(["--dry-run", "report"]), ("report", True))

    def test_case_3(self):
        self.assertEqual(arguments(["report", "--dry-run"]), ("report", True))

    def test_case_4(self):
        with self.assertRaises(SystemExit) as caught:
            arguments([])
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
