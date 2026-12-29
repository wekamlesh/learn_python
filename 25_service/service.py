"""Local teaching service. Use a single process and a private database."""

import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field


class Submission(BaseModel):
    key: str = Field(min_length=1, max_length=64, pattern=r"^[a-zA-Z0-9_-]+$")
    title: str = Field(min_length=1, max_length=120, pattern=r"\S")


def create_app(path):
    @asynccontextmanager
    async def lifespan(app):
        db = sqlite3.connect(path)
        try:
            db.execute(
                "CREATE TABLE IF NOT EXISTS tasks("
                "id INTEGER PRIMARY KEY, request_key TEXT UNIQUE NOT NULL, title TEXT NOT NULL)"
            )
            app.state.db = db
            yield
        finally:
            db.close()

    app = FastAPI(title="Task desk", lifespan=lifespan)

    @app.get("/ready")
    async def ready():
        app.state.db.execute("SELECT 1 FROM tasks LIMIT 1")
        return {"ready": True}

    @app.post("/tasks", status_code=201)
    async def submit(item: Submission, response: Response):
        db = app.state.db
        with db:
            result = db.execute(
                "INSERT INTO tasks(request_key, title) VALUES (?, ?) "
                "ON CONFLICT(request_key) DO NOTHING",
                (item.key, item.title),
            )
            task_id, title = db.execute(
                "SELECT id, title FROM tasks WHERE request_key = ?", (item.key,)
            ).fetchone()
            if title != item.title:
                raise HTTPException(409, "Key already used for another title")
            if result.rowcount == 0:
                response.status_code = 200
        return {"id": task_id, "title": title}

    return app


app = create_app(Path(__file__).with_name("db.sqlite3"))
