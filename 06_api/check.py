from fastapi.testclient import TestClient
import unittest

from work import app


client = TestClient(app)


class Challenge(unittest.TestCase):
    def test_example(self):
        response = client.get("/tasks/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"id": 1, "title": "Read"})

    def test_edge_case(self):
        self.assertEqual(client.get("/tasks/1").status_code, 200)
        self.assertEqual(client.get("/tasks/99").status_code, 404)

    def test_variation(self):
        self.assertEqual(client.get("/tasks/bad").status_code, 422)


if __name__ == "__main__":
    unittest.main()
