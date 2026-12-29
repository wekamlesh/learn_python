import json
import unittest

from work import open_ids


class Challenge(unittest.TestCase):
    def test_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            open_ids("[")

    def test_example(self):
        self.assertEqual(open_ids('[{"id":7,"status":"open"},{"id":8,"status":"closed"}]'), [7])

    def test_edge_case(self):
        self.assertEqual(open_ids('[{"id":1}]'), [])

    def test_variation(self):
        self.assertEqual(open_ids('[{"id":3,"status":"open"},{"id":2,"status":"open"}]'), [3, 2])


if __name__ == "__main__":
    unittest.main()
