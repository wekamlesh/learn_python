import pytest
from fastapi.testclient import TestClient

from service import create_app


def test_restart_and_replay(tmp_path):
    path = tmp_path / "tasks.db"
    payload = {"key": "first", "title": "Read"}
    with TestClient(create_app(path)) as client:
        assert client.get("/ready").json() == {"ready": True}
        created = client.post("/tasks", json=payload)
        assert created.status_code == 201
        assert created.json() == {"id": 1, "title": "Read"}
    with TestClient(create_app(path)) as client:
        replay = client.post("/tasks", json=payload)
        assert replay.status_code == 200
        assert replay.json() == created.json()
        assert (
            client.post("/tasks", json=dict(payload, title="Other")).status_code == 409
        )
        assert client.post("/tasks", json=dict(payload, key="second")).json()["id"] == 2


@pytest.mark.parametrize(
    "body", [{}, {"key": "", "title": "Go"}, {"key": "a", "title": " "}]
)
def test_reject_invalid(body):
    with TestClient(create_app(":memory:")) as client:
        assert client.post("/tasks", json=body).status_code == 422
