# 7. Automation tool

Run independent jobs concurrently and collect their reports.

## Lesson

Predict the value and type before running the example.

Calling an async function creates a coroutine. `asyncio.run` starts an event loop and `await` lets another ready task run.

Run from the repository root.

```sh
python3 07_automation/example.py
```

Expected output from [example.py](example.py) is `BACKUP`.

### Lab · Watch a coroutine yield control

**Predict** — Which message appears between waiting and running?

```console
$ python3 07_automation/lab.py backup
backup: waiting
Controller: ready
backup: running
Result: BACKUP
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/automation.html)

create_task schedules a worker. The controller yields once so the worker can reach the event. Setting the event lets the worker resume. Awaiting the task collects its result. An event coordinates the two coroutines without guessing how many milliseconds a job takes.

### Change one input

```sh
python3 07_automation/lab.py sync
```

The order is unchanged. The final result is SYNC.

[Supporting reference](https://docs.python.org/3/library/asyncio-sync.html#asyncio.Event)

## Project

Edit [work.py](work.py). Await the supplied async worker once per name concurrently. Return results in input order, including duplicates. An empty batch returns an empty list.

1. Run an empty batch. Decide what shape the result must have even when there is no work.
2. Prepare one worker call for each name, including duplicates. Start the jobs together before collecting the results.
3. Compare input order with completion order. Use the supplied check to catch accidentally serial execution.

## Test

The first [test](check.py) expects the following result using the setup in check.py.

```python
>>> batch(["sync", "save"])
["SYNC", "SAVE"]
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 07_automation/check.py -v Challenge.test_example
python3 07_automation/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

Awaiting each job inside a loop serializes the work. Explore `asyncio.gather` with unpacking.

</details>

### Debug a failure

If the outputs look right but the concurrency assertion fails, find the first await inside your loop. Did the second job get a chance to start?

**Explain** — If the second job finishes first, why might the caller still want the first result at index zero?

### Improve and explain

Add logging for job failures. Package a CLI with a `pyproject.toml` console script and test it in a virtual environment. Explain how to handle a failed job without losing the other results. See [packaging guidance](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).

[Official reference](https://docs.python.org/3/library/asyncio-task.html) · [Record progress](../PROGRESS.md)
