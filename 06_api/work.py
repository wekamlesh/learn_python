from fastapi import FastAPI, HTTPException

app = FastAPI()
tasks = {1: {"id": 1, "title": "Read"}}


def read_task(task_id: int):
    """Register `GET /tasks/{task_id}` on the supplied app."""
    raise NotImplementedError("Try the first challenge in README.md")
