import unittest

from work import destination


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(destination("Photo.JPG"), "jpg/Photo.JPG")

    def test_edge_case(self):
        self.assertEqual(destination("logs.tar.gz"), "gz/logs.tar.gz")

    def test_variation(self):
        self.assertEqual(destination(".env"), "other/.env")


if __name__ == "__main__":
    unittest.main()
