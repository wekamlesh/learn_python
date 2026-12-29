# Python through 25 projects

Start with [expense totals](01_expenses/README.md) or jump to the [Python refresher](08_quotas/README.md) for projects 08–11. Run all commands from the repository root.

## Start here

Projects 01–04 and 07 only need Python 3.9 or later.

**1. Lesson** — Run the example, then add a refund in the lab.

```sh
python3 01_expenses/example.py
python3 01_expenses/lab.py 120 40 80 -10
```

The example prints `240`. The lab ends with `Receipt 4: -10 | spent 230`. Change `-10` to `-40` and predict the new balance.

**2. Project** — Open [work.py](01_expenses/work.py) and implement [one total per category](01_expenses/README.md#project).

**3. Test** — Check your solution.

```sh
python3 01_expenses/check.py -v
```

The starter raises `NotImplementedError` until you implement it. Once you see `OK`, try a new input and record your result in [PROGRESS.md](PROGRESS.md).

## Setup

For the full course, install [uv](https://docs.astral.sh/uv/) and run these commands once on macOS or Linux. Skip the first line if you already have a course `.venv`.

```sh
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt -r docs/requirements.txt
```

In each new terminal, run `source .venv/bin/activate`. You can read every lesson directly in its README.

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

See the [local service guide](docs/operations.rst) for the capstone.

## Optional browser preview

After [setup](#setup), build the guides and start the local server.

```sh
python3 -m sphinx -b html docs docs/_build/html
python3 -m http.server 8080 --bind 127.0.0.1 --directory docs/_build/html
```

Open [the course](http://127.0.0.1:8080/). Press Ctrl+C to stop the server.

## Course checks

- `python3 scripts/verify.py` builds the guides and checks the examples, labs and integration tests.
- `python3 scripts/check_wheel.py` builds and tests the project 23 CLI in a temporary environment.

These checks run separately from your exercises. The [CI workflow](.github/workflows/course.yml) uses Python 3.12 and [pinned dependencies](requirements-ci.txt).
