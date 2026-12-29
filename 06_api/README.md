# 6. REST API

Expose task data through a local FastAPI service.

## Lesson

Predict the value and type before running the example.

A route decorator connects an HTTP method and URL to a function. TestClient makes a request in memory.

Run from the repository root. Activate the [virtual environment](../README.md#setup) first.

```sh
python3 06_api/example.py
```

Expected output from [example.py](example.py) is `200`.

### Lab · Trace a request through FastAPI

**Predict** — Which request reaches the Python function?

```console
$ python3 06_api/lab.py /pages/2 /pages/bad /missing
/pages/2 200 {'next': 3}
/pages/bad 422 Unprocessable Entity
/missing 404 Not Found
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/api.html)

A registered path selects the route. An integer annotation then validates its argument. Only the first request reaches page(). The other requests stop at different steps, so 422 and 404 tell you different things. TestClient performs this experiment in memory.

### Change one input

```sh
python3 06_api/lab.py /pages/0
```

Zero is a valid integer. The handler returns the next page, 1.

[Supporting reference](https://fastapi.tiangolo.com/tutorial/path-params/)

## Project

Edit [work.py](work.py). Register `GET /tasks/{task_id}` on the supplied app. Return the matching task, raise HTTP 404 for unknown IDs and let FastAPI validate integer IDs (422 for invalid text).

1. Register the route on the existing app. Keep the path parameter and function argument names identical.
2. Look up a known integer and compare both status and JSON body.
3. Try an unknown integer and invalid text separately. Make the first produce an HTTP error and leave type validation to FastAPI.

## Test

The first [test](check.py) expects the following result using the setup in check.py.

```python
>>> client.get("/tasks/1").json()
{"id": 1, "title": "Read"}
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 06_api/check.py -v Challenge.test_example
python3 06_api/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

Returning an error dictionary alone normally sends 200. Look up `HTTPException`.

</details>

### Debug a failure

If every URL returns 404, check route registration before debugging the task dictionary. An error dictionary alone can still produce 200.

**Explain** — Why does a missing route make a test for an unknown ID pass accidentally?

### Improve and explain

Run `python3 -m uvicorn work:app --app-dir 06_api` from the root and visit http://127.0.0.1:8000/docs. Add POST /tasks with a nonempty title and test for 201. Explain validation versus lookup errors.

[Official reference](https://fastapi.tiangolo.com/tutorial/handling-errors/) · [Record progress](../PROGRESS.md)
