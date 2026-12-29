Run a local release rehearsal
=============================

Use a private development machine and synthetic data. This exercise runs one
local process with SQLite. It makes no external deployment.

Lesson
------

A saved request key lets the service recognize a retry after a restart.
Predict which should stay the same when you replay a request, the HTTP
status, the task ID, or both.

Project
-------

Start the local service and create one task. Save its key and ID for the restart drill.

Follow the setup in the root README and activate the environment.
Run the checks below, then start the service. Only the checks run in
``.github/workflows/course.yml`` on pushes and pull requests. A failing
step stops the job. The workflow has no publishing credentials.

.. code-block:: shell

   python3 scripts/verify.py
   python3 scripts/check_wheel.py
   python3 -m uvicorn service:app --app-dir 25_service --host 127.0.0.1 --port 8000

The package check builds the project 23 CLI, installs its wheel outside the
source tree and runs the installed command. Project 25 runs separately from
source. Leave the service in the foreground while you open a second terminal.

Create a task
^^^^^^^^^^^^^

.. code-block:: shell

   curl -i http://127.0.0.1:8000/ready
   curl -i -H 'Content-Type: application/json' \
     -d '{"key":"drill-1","title":"Read"}' http://127.0.0.1:8000/tasks

Expect readiness to return 200. Use a new key for each drill. A new submission
returns 201. Record its ID.

Test
----

Repeat the same POST and verify a 200 response with
the same ID. Change only the title and expect 409. Send a blank title for 422.
Inspect the interactive schema at http://127.0.0.1:8000/docs.

Recover after interruption
^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Stop the server with Ctrl+C after a successful write. Start it again with
   the same server command and repeat the original POST.
#. Expect 200 and the same ID. A 201 means the previous key was lost. Verify
   that the process opened the same file at ``25_service/db.sqlite3``.
#. If readiness fails, stop the rollout and inspect startup logs, disk space
   and file permissions. Keep the existing database intact. Rehearse recovery
   on a disposable copy made while the service is stopped.
#. For a release rollback, use the last tested artifact with a compatible schema.
   Verify readiness and replay before resuming traffic. A destructive schema
   change requires a separate restore or migration plan.

Before public deployment
^^^^^^^^^^^^^^^^^^^^^^^^

This example deliberately omits authentication, tenant isolation and TLS.
The single SQLite connection performs blocking operations on the event loop.
Keep it on loopback. For a deployed variant, design authorization per task,
scope request keys by tenant, cap request sizes, isolate blocking I/O, and
test concurrent writes against the intended database.

Build from locked dependencies, run as a non-root user and keep secrets out
of images and logs. Test backups and schema upgrades against staging data.
Measure error rate, latency and saturation before increasing traffic. Set
rollback thresholds using a measured baseline. A readiness response alone
does not establish capacity or data integrity.
