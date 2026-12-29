# Python through 25 projects

Turn three receipts into a spending summary, build a task API and run independent jobs concurrently. Each project has a small example, a runnable experiment and an exercise you implement yourself.

## Start with a refund

From the repository root, run this with Python 3.9 or later. No dependencies are needed for the first four projects.

```sh
python3 01_expenses/lab.py 120 40 80 -10
```

The last line should be `Receipt 4: -10 | spent 230`. Change the refund to -40 and predict the new total. Then open [the first exercise](01_expenses/README.md#build) and split the spending by category in [work.py](01_expenses/work.py).

## Choose a project

| Project | What you build | Python to focus on |
| --- | --- | --- |
| [01 · Expenses](01_expenses/README.md) | Category totals with refunds | Tuple unpacking, dictionary defaults |
| [02 · Organizer](02_organizer/README.md) | File destinations without moving files | Path objects, suffixes, normalization |
| [03 · Client](03_client/README.md) | Open ticket IDs from a JSON response | Decoding, optional fields, exceptions |
| [04 · Tasks](04_tasks/README.md) | A pending-task query | Dataclasses, SQLite, connection ownership |
| [05 · Dashboard](05_dashboard/README.md) | A terminal bar chart | pandas grouping, string formatting |
| [06 · API](06_api/README.md) | A task endpoint with validation | FastAPI routes, errors, TestClient |
| [07 · Automation](07_automation/README.md) | A concurrent job runner | Coroutines, scheduling, result order |
| [08 · Quota calculator](08_quotas/README.md) | `page_count` | Types, comparisons and control flow |
| [09 · Event deduplication](09_dedupe/README.md) | `unique` | Sets, comprehensions and algorithm complexity |
| [10 · Request log parser](10_parser/README.md) | `status` | Strings, regular expressions and input validation |
| [11 · Invoice ledger](11_ledger/README.md) | `invoice` | Decimal arithmetic, dates and time zones |
| [12 · Shipping policies](12_policies/README.md) | `shipping` | Classes, dataclasses, inheritance and protocols |
| [13 · Call instrumentation](13_wrappers/README.md) | `count_calls` | Functions, closures, decorators and metadata |
| [14 · Streaming batches](14_streams/README.md) | `batches` | Iterators, generators and lazy evaluation |
| [15 · CSV ingestion](15_imports/README.md) | `quantity` | Context managers, file I/O and exception handling |
| [16 · Service configuration](16_settings/README.md) | `settings` | Environment variables, validation and secrets |
| [17 · Notification tests](17_testing/README.md) | `notify` | pytest fixtures, mocking and dependency injection |
| [18 · Bounded retries](18_retries/README.md) | `retry` | Timeouts, backoff and fault handling |
| [19 · Atomic transfers](19_transactions/README.md) | `transfer` | Transactions, constraints and rollback |
| [20 · Parallel workers](20_workers/README.md) | `process` | Threads, multiprocessing and bounded concurrency |
| [21 · Performance investigation](21_profiling/README.md) | `slowest` | Profiling, memory and heaps |
| [22 · Operational telemetry](22_signals/README.md) | `event` | Logging, metrics and redaction |
| [23 · Package a CLI](23_packaging/README.md) | `arguments` | Modules, imports, packaging and uv |
| [24 · Release gate](24_release/README.md) | `promote` | CI, versioned builds and rollback |
| [25 · Task service capstone](25_service/README.md) | `classify` | API validation, persistence and idempotency |

For data practice, try 01 and 05 together. For a service, work through 03, 04 and 06. Keep your place in [PROGRESS.md](PROGRESS.md).

## Production learning path

Keep your original project numbers. Move between tracks as needed.

- **Core Python** · 08–11, then 01–03 for practical input handling.
- **Design and data** · 12–15, then 04–05 for storage and analysis.
- **Reliable services** · 06–07 and 16–19 for configuration, testing and recovery.
- **Runtime behavior** · 20–22 for concurrency, profiling and telemetry.
- **Delivery** · 23–25 for packaging, CI and the [local service runbook](docs/operations.rst).

Use `make service` to start [Task desk](http://127.0.0.1:8000/docs) on loopback. Keep the course server on port 8080. The service is a local training example with no authentication. Use synthetic data only.

## Setup

Use a terminal with [uv](https://docs.astral.sh/uv/) and Make. The commands below assume macOS or Linux. The repository uses Python 3.9.6 locally. Python 3.12 is also a suitable choice for a fresh environment.

```sh
make docs-setup
source .venv/bin/activate
make docs-serve
```

Setup creates or reuses `.venv` and installs both requirements files. Activate the environment in each new shell for pandas and FastAPI. Open [the course](http://127.0.0.1:8080/) and leave the server running while you work in another terminal. Stop it with Ctrl+C. If the port is busy, use `make docs-serve PORT=8081` and visit port 8081.

## Work through one feature

1. Run `example.py` and predict its output. Use `lab.py --help` to discover inputs.
2. Edit the project's `work.py`. The initial stub is intentionally unfinished.
3. Run a focused test, then the entire challenge. For the expense tracker use the commands below.
4. Try an unseen input. Record your result and explain one design choice. Ask for a hint or review using the [coaching guide](AGENTS.md).

```sh
python3 01_expenses/check.py -v Challenge.test_example
python3 01_expenses/check.py -v
```

If a check fails, read the last traceback line first. Compare the actual value **and type** to the expected result. A function that prints the right answer may still return `None`.

## Maintain the guides

| Command | Result |
| --- | --- |
| `make docs` | Rebuild [Sphinx sources](docs/) into `docs/_build/html`. Refresh the browser after edits. |
| `make docs-test` | Build with warnings treated as errors and run the interactive examples. |
| `make verify` | Also replay all 25 examples, 25 labs and 18 input variations, plus pytest integration checks against the documentation. |

Run `make package-test` for an isolated wheel build and CLI smoke check. The course checks run separately from your challenge tests. A green documentation build leaves your progress checklist unchanged.

## Reproduce the CI environment

The workflow checks Python 3.12 with [pinned versions](requirements-ci.txt). Keep this separate from the default classroom environment.

```sh
uv venv --python 3.12 .venv-ci
uv pip install --python .venv-ci/bin/python -r requirements-ci.txt -r requirements.txt -r docs/requirements.txt
make verify package-test PYTHON=.venv-ci/bin/python
```

When changing dependencies, regenerate the pins with the command at the top of the file. Review the diff and rerun the checks before using the new set.
