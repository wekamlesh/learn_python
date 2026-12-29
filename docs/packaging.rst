23. Package a CLI
=================

**Modules, imports, packaging and uv**

Why can importing a module accidentally run a command?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../23_packaging/example.py
   :language: python

.. code-block:: console

   $ python3 23_packaging/example.py
   main

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 23_packaging/lab.py release
   build/release

A package groups modules behind an import path. The lab imports a public function. The console script in pyproject.toml resolves to a callable after installation. Keep argument parsing inside that callable so tests can import it safely.

.. literalinclude:: ../23_packaging/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 23_packaging/lab.py preview
   build/preview

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Inspect installed distribution metadata separately from importing application code.

.. doctest::

   >>> from importlib.metadata import version
   >>> bool(version("Sphinx"))
   True

Project
-------

Edit ``23_packaging/work.py``. Parse a required positional name and an optional --dry-run flag using argparse. Return name and flag. Invalid arguments must exit with status 2.

.. code-block:: python

   def arguments(argv: list[str]) -> tuple[str, bool]: ...

Pass an explicit list of arguments without modifying the shell.
Read the checks in ``23_packaging/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 23_packaging/check.py -v Challenge.test_example
   python3 23_packaging/check.py -v

.. hint::

   Pass argv directly to parse_args so the caller can supply test inputs without changing sys.argv.

Production review
^^^^^^^^^^^^^^^^^

Build the wheel with uv build --wheel 23_packaging. Install it in a fresh environment outside the source tree. Why does that reveal missing package files?

.. code-block:: shell

   python3 scripts/check_wheel.py

`Official reference <https://packaging.python.org/en/latest/tutorials/packaging-projects/>`_
