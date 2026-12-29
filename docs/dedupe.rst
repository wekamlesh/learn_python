9. Event deduplication
======================

**Sets, comprehensions and algorithm complexity**

Which customer appears more than once?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../09_dedupe/example.py
   :language: python

.. code-block:: console

   $ python3 09_dedupe/example.py
   2

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 09_dedupe/lab.py b,a,b,c
   received=4 unique=3

A set answers membership queries without a linear scan in the usual case. A separate list can preserve arrival order. Keeping all seen IDs consumes memory proportional to the number of unique IDs.

.. literalinclude:: ../09_dedupe/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 09_dedupe/lab.py a,a,a
   received=3 unique=1

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A copy gives you a snapshot before mutating a list.

.. doctest::

   >>> ids = ["a", "a"]
   >>> snapshot = ids.copy()
   >>> ids.pop()
   'a'
   >>> snapshot
   ['a', 'a']

Project
-------

Edit ``09_dedupe/work.py``. Return distinct IDs in first-seen order, case sensitive. Leave the original list untouched.

.. code-block:: python

   def unique(ids: list[str]) -> list[str]: ...

Compare two identical IDs with differently cased IDs.
Read the checks in ``09_dedupe/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 09_dedupe/check.py -v Challenge.test_example
   python3 09_dedupe/check.py -v

.. hint::

   Sorting changes arrival order. Compare your output with the first occurrence of each ID.

Production review
^^^^^^^^^^^^^^^^^

What happens to memory if the stream never ends? Design a deduplication window and explain when a replay becomes possible.

`Official reference <https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset>`_
