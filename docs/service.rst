25. Task service capstone
=========================

**API validation, persistence and idempotency**

What should a client see after submitting the same request twice?

Run the example
---------------

.. literalinclude:: ../25_service/example.py
   :language: python

.. code-block:: console

   $ python3 25_service/example.py
   Task desk

Trace the lab
-------------

.. code-block:: console

   $ python3 25_service/lab.py Read
   201 1
   200 1
   409 conflict

A unique database key prevents duplicates. A successful first write returns 201. An identical replay returns the original resource with 200. Reusing a key for another title returns 409. A retry must preserve both the key and the payload.

.. literalinclude:: ../25_service/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 25_service/lab.py Build
   201 1
   200 1
   409 conflict

Inspect the behavior
--------------------

A retry can send an equal payload without reusing the same mutable object.

.. doctest::

   >>> request = {"key": "drill", "title": "Read"}
   >>> retry = request.copy()
   >>> retry == request, retry is request
   (True, False)

Build and check
---------------

Edit ``25_service/work.py``. Implement the decision rule used by the service. None means no saved title. Return 201 for new, 200 for identical and 409 for conflicting titles. Compare exactly, including case.

.. code-block:: python

   def classify(previous: str | None, incoming: str) -> int: ...

Submit a new key, replay it, then change its payload. Work through the example first and then repeat with the full test file.
The untouched starter raises NotImplementedError.

.. code-block:: shell

   python3 25_service/check.py -v Challenge.test_example
   python3 25_service/check.py -v

.. hint::

   A missing record and an empty string are different states. Check for None explicitly.

Production review
-----------------

Use your classifier in a separate copy of the service. Repeat the contract tests and rehearse a restart with the same database. What changes when multiple replicas need shared state?

.. code-block:: shell

   python3 -m pytest -q 25_service

See :doc:`operations` for a restart drill and deployment limits.

.. literalinclude:: ../25_service/service.py
   :language: python
   :linenos:

`Official reference <https://fastapi.tiangolo.com/tutorial/testing/>`_
