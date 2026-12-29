12. Shipping policies
=====================

**Classes, dataclasses, inheritance and protocols**

Can the caller use a new pricing rule without checking the class name?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../12_policies/example.py
   :language: python

.. code-block:: console

   $ python3 12_policies/example.py
   Parcel(grams=250)

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 12_policies/lab.py 4
   12

A frozen dataclass gives a value object a generated initializer and blocks field reassignment. A Protocol describes required behavior without forcing a shared parent class. Composition lets each order receive its own policy.

.. literalinclude:: ../12_policies/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 12_policies/lab.py 0
   0

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Inheritance can reuse an implementation. A protocol also accepts unrelated objects with the same method.

.. doctest::

   >>> class Base:
   ...     def fee(self):
   ...         return 3
   >>> class Express(Base):
   ...     def fee(self):
   ...         return super().fee() + 2
   >>> Express().fee()
   5

Project
-------

Edit ``12_policies/work.py``. Reject negative units with ValueError. Otherwise call the supplied policy.quote exactly once, even for zero units. Return its result.

.. code-block:: python

   def shipping(units: int, policy: Policy) -> int: ...

Compare a per-unit policy with a flat fee at zero units.
Read the checks in ``12_policies/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 12_policies/check.py -v Challenge.test_example
   python3 12_policies/check.py -v

.. hint::

   The protocol is a type contract. The object passed at runtime could charge a flat fee.

Production review
^^^^^^^^^^^^^^^^^

Add an express policy with a minimum fee. When would inheriting a rule cause accidental coupling?

`Official reference <https://docs.python.org/3/library/typing.html#typing.Protocol>`_
