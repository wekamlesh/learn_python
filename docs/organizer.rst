2. File organizer
=================

Preview a cleanup of your Downloads folder without moving files.

Lesson
------

From the repository root with the :doc:`environment activated <index>`, predict
the value and type before running this file.

.. literalinclude:: ../02_organizer/example.py
   :language: python
   :caption: 02_organizer/example.py

.. code-block:: console

   $ python3 02_organizer/example.py
   .jpg

Separate the name from its suffix
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A ``Path`` describes a location even if the file does not exist. Constructing a path is safe for a preview. Calling ``rename`` changes the file system, so keep it out of this function.

.. doctest::

   >>> from pathlib import Path
   >>> Path("logs.tar.gz").suffixes
   ['.tar', '.gz']
   >>> Path(".env").suffix
   ''
   >>> str(Path("jpg") / "Photo.JPG")
   'jpg/Photo.JPG'

Use the final suffix to classify an archive. Preserve the spelling of the original name so the preview matches the file on disk.

Read paths without moving files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Predict** — How many suffixes does a hidden file have?

.. code-block:: console

   $ python3 02_organizer/lab.py Photo.JPG logs.tar.gz .env
   Photo.JPG: stem='Photo', suffixes=['.JPG']
   logs.tar.gz: stem='logs.tar', suffixes=['.tar', '.gz']
   .env: stem='.env', suffixes=[]

A path has several useful views. The name keeps its original case. The stem removes only the final suffix, so logs.tar survives. The suffixes list is empty for .env. The lab only inspects strings and works even for files that do not exist.

.. literalinclude:: ../02_organizer/lab.py
   :language: python
   :caption: 02_organizer/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 02_organizer/lab.py "My Photo.PNG" README

The quotes keep the space inside one filename. README has no suffix.

`Read the supporting reference <https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.suffixes>`_

Project
-------

Edit ``02_organizer/work.py``. For a single filename, return ``extension/original_name``. Use the last extension in lowercase without the dot. Use ``other`` when there is no extension.

.. code-block:: python

   def destination(name: str) -> str: ...

1. Classify one ordinary filename and keep its spelling intact.
2. Decide which part to normalize for a mixed-case extension. Compare a hidden file with an archive.
3. Return the planned relative path as text. No file should be created or moved.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 02_organizer/check.py -v Challenge.test_example
   python3 02_organizer/check.py -v

Check that ``logs.tar.gz`` goes under ``gz`` and ``.env`` goes under ``other``. Why would splitting at the first dot fail?

.. hint::

   A leading dot can indicate a hidden file. Compare ``Path('.env').suffix`` with splitting on a dot.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

If the folder contains a leading dot, inspect the exact suffix value. If the filename changes case, check where you called lower().

**Explain before moving on** — What would happen if you used the first suffix for a compressed archive?

Try one more change
^^^^^^^^^^^^^^^^^^^

Preview a list of moves in a temporary directory. Raise and catch ``FileExistsError`` if the target already exists. Explain how you avoid overwrites.

`Official reference <https://docs.python.org/3/library/pathlib.html>`_
