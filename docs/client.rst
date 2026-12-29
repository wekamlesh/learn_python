3. API client
=============

Turn a JSON response into a list of open tickets.

Run the example
---------------

From the repository root with the :doc:`environment activated <index>`, predict
the output before running this file.

.. literalinclude:: ../03_client/example.py
   :language: python
   :caption: 03_client/example.py

.. code-block:: console

   $ python3 03_client/example.py
   7

Follow the type changes
-----------------------

An HTTP response can arrive as bytes. Decode it to text, then parse the text into Python objects. Keeping the parser independent lets you test a broken response without running a server.

.. doctest::

   >>> import json
   >>> raw = b'[{"id": 7}, {"id": 8, "status": "open"}]'
   >>> tickets = json.loads(raw.decode("utf-8"))
   >>> type(tickets).__name__
   'list'
   >>> tickets[0].get("status", "unknown")
   'unknown'

Missing data inside a valid ticket differs from invalid JSON. Returning an empty list for a broken response would hide a failure from the caller.

Inspect the response before filtering
-------------------------------------

**Predict** — Will a missing status stop the entire batch?

.. code-block:: console

   $ python3 03_client/lab.py '[{"id":7,"status":"open"},{"id":2}]'
   Tickets: 2
   7: open
   2: unknown

The single quotes keep the JSON intact in a shell. Inside the array, JSON uses double quotes. The lab converts text to a list once and displays a fallback for missing fields. Its command-line error messages belong at the boundary. Your parser should let JSONDecodeError reach the caller.

.. literalinclude:: ../03_client/lab.py
   :language: python
   :caption: 03_client/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 03_client/lab.py '[]'

The response is valid JSON with zero tickets. Compare that with an incomplete array such as a lone opening bracket.

`Read the supporting reference <https://docs.python.org/3/library/stdtypes.html#dict.get>`_

Build and check
---------------

1. Decode a valid empty array and inspect the type of the result.
2. Keep only tickets whose status is exactly open. Use their IDs and preserve the input order.
3. Check a missing status, a closed ticket and malformed JSON separately.

.. code-block:: python

   def open_ids(body: str) -> list[int]: ...

Edit ``03_client/work.py``. Decode the JSON array. Return IDs with status ``open`` in response order. Ignore missing statuses. Let malformed JSON raise ``JSONDecodeError``.

.. code-block:: shell

   python3 03_client/check.py

Put ticket 8 before ticket 3, both open. The result must keep that order. Try passing a lone opening bracket as well.

.. hint::

   The response is text until you decode it. Use a dictionary lookup that tolerates missing status fields.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

A KeyError for status means you assumed every ticket had that field. A JSONDecodeError happens earlier, while reading the text.

Run a single test while iterating, then run the full file again.

.. code-block:: shell

   python3 03_client/check.py -v Challenge.test_example

**Explain before moving on** — Why can returning an empty list for a failed parse hide an outage?

Try one more change
-------------------

Save the sample JSON as ``tickets.json`` in this project. From that folder run ``python3 -m http.server 8000 --bind 127.0.0.1``. In a second terminal use ``urllib.request.urlopen`` with a timeout to fetch ``http://127.0.0.1:8000/tickets.json``. Decode the bytes and reuse your parser. Stop the server with Ctrl+C. Explain how a timeout differs from invalid JSON.

`Official reference <https://docs.python.org/3/library/json.html>`_
