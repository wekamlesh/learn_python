import unittest

from work import event


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            event({"request_id": "x", "status": 503, "token": "demo"}),
            {"request_id": "x", "status": 503, "level": "ERROR"},
        )

    def test_case_2(self):
        self.assertEqual(
            event({"request_id": "a", "status": 404, "body": "secret"}),
            {"request_id": "a", "status": 404, "level": "INFO"},
        )

    def test_case_3(self):
        with self.assertRaises(KeyError) as caught:
            event({"status": 200})

    def test_case_4(self):
        self.assertEqual(
            event({"request_id": "b", "status": 500}),
            {"request_id": "b", "status": 500, "level": "ERROR"},
        )


if __name__ == "__main__":
    unittest.main()
