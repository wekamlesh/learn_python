10. Request log parser
======================

**Strings, regular expressions and input validation**

Does a prefix match validate the whole record?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../10_parser/example.py
   :language: python

.. code-block:: console

   $ python3 10_parser/example.py
   True

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 10_parser/lab.py "GET 204"
   ('GET', '204')

A full match rejects unexpected trailing fields. Character classes define the accepted alphabet. Parsing the shape alone does not validate a numeric range.

.. literalinclude:: ../10_parser/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 10_parser/lab.py "GET 204 extra"
   invalid

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Python recognizes non-ASCII digits. Check the alphabet when a protocol requires ASCII.

.. doctest::

   >>> "٢".isdigit(), "٢".isascii()
   (True, False)

Project
-------

Edit ``10_parser/work.py``. Accept an uppercase ASCII method, one space and a three-digit ASCII status from 100 through 599. Raise ValueError otherwise.

.. code-block:: python

   def status(line: str) -> int: ...

Start with GET 200 and then add a trailing space.
Read the checks in ``10_parser/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 10_parser/check.py -v Challenge.test_example
   python3 10_parser/check.py -v

.. hint::

   Check the shape before converting the status. A string with leading signs can still be accepted by int.

Production review
^^^^^^^^^^^^^^^^^

How would you count bad records without logging raw lines containing personal data?

`Official reference <https://docs.python.org/3/library/re.html#re.fullmatch>`_
