6. REST API
===========

Expose task data through a local FastAPI service.

Lesson
------

From the repository root with the :doc:`environment activated <index>`, predict
the value and type before running this file.

.. literalinclude:: ../06_api/example.py
   :language: python
   :caption: 06_api/example.py

.. code-block:: console

   $ python3 06_api/example.py
   200

Inspect a response
^^^^^^^^^^^^^^^^^^

A decorator registers the URL when Python imports the module. TestClient calls the application in memory. You can inspect both the HTTP status and the decoded response body without opening a port.

.. doctest::

   >>> from fastapi import FastAPI
   >>> from fastapi.testclient import TestClient
   >>> app = FastAPI()
   >>> @app.get("/double/{number}")
   ... def double(number: int):
   ...     return {"value": number * 2}
   >>> client = TestClient(app)
   >>> client.get("/double/3").json()
   {'value': 6}
   >>> client.get("/double/abc").status_code
   422

The parameter name in braces must match the function argument. FastAPI validates the integer before calling the function. An unknown integer reaches your lookup.

Trace a request through FastAPI
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Predict** — Which request reaches the Python function?

.. code-block:: console

   $ python3 06_api/lab.py /pages/2 /pages/bad /missing
   /pages/2 200 {'next': 3}
   /pages/bad 422 Unprocessable Entity
   /missing 404 Not Found

A registered path selects the route. An integer annotation then validates its argument. Only the first request reaches page(). The other requests stop at different steps, so 422 and 404 tell you different things. TestClient performs this experiment in memory.

.. literalinclude:: ../06_api/lab.py
   :language: python
   :caption: 06_api/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 06_api/lab.py /pages/0

Zero is a valid integer. The handler returns the next page, 1.

`Read the supporting reference <https://fastapi.tiangolo.com/tutorial/path-params/>`_

Project
-------

Edit ``06_api/work.py``. Register ``GET /tasks/{task_id}`` on the supplied app. Return the matching task, raise HTTP 404 for unknown IDs and let FastAPI validate integer IDs (422 for invalid text).

.. code-block:: python

   def read_task(task_id: int): ...

1. Register the route on the existing app. Keep the path parameter and function argument names identical.
2. Look up a known integer and compare both status and JSON body.
3. Try an unknown integer and invalid text separately. Make the first produce an HTTP error and leave type validation to FastAPI.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 06_api/check.py -v Challenge.test_example
   python3 06_api/check.py -v

Expect 200 for task 1, 404 for task 99 and 422 for bad text. A missing route can also produce 404, so test a successful lookup first.

.. hint::

   Returning an error dictionary alone normally sends 200. Look up ``HTTPException``.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

If every URL returns 404, check route registration before debugging the task dictionary. An error dictionary alone can still produce 200.

**Explain before moving on** — Why does a missing route make a test for an unknown ID pass accidentally?

Try one more change
^^^^^^^^^^^^^^^^^^^

Run ``python3 -m uvicorn work:app --app-dir 06_api`` from the root and visit http://127.0.0.1:8000/docs. Add POST /tasks with a nonempty title and test for 201. Explain validation versus lookup errors.

`Official reference <https://fastapi.tiangolo.com/tutorial/handling-errors/>`_
