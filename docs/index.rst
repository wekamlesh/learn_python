Python through 25 projects
==========================

Every article follows **Lesson → Project → Test**. Explore a Python example,
build a feature in ``work.py``, then run the checks in ``check.py``.

**Start with a refund.** Three purchases cost 120, 40 and 80 rupees.
A refund arrives for 10. Predict the final balance, then run the first lab
from the repository root.

.. code-block:: console

   $ python3 01_expenses/lab.py 120 40 80 -10
   Receipt 1: +120 | spent 120
   Receipt 2: +40 | spent 160
   Receipt 3: +80 | spent 240
   Receipt 4: -10 | spent 230

Now try a refund of 40. Once you can explain the balance, open
:doc:`expenses` to calculate spending by category.

.. toctree::
   :caption: First applications
   :maxdepth: 1

   expenses
   organizer
   client
   tasks
   dashboard
   api
   automation

.. toctree::
   :caption: Language essentials
   :maxdepth: 1

   quotas
   dedupe
   parser
   ledger

.. toctree::
   :caption: Design and data flow
   :maxdepth: 1

   policies
   wrappers
   streams
   imports

.. toctree::
   :caption: Reliable systems
   :maxdepth: 1

   settings
   testing
   retries
   transactions

.. toctree::
   :caption: Runtime and operations
   :maxdepth: 1

   workers
   profiling
   signals

.. toctree::
   :caption: Delivery and capstone
   :maxdepth: 1

   packaging
   release
   service
   operations

Choose a route
--------------

* **Language refresher.** Start with :doc:`quotas`, :doc:`dedupe`, :doc:`parser` and :doc:`ledger` to practice data types, validation and exact arithmetic.
* **Production engineering.** Follow :doc:`settings` through :doc:`transactions`, measure behavior with :doc:`profiling` and :doc:`signals`, then complete :doc:`packaging`, :doc:`release` and :doc:`service`.

* **Data analysis.** Start with :doc:`expenses`, then turn grouped totals
  into a terminal chart in :doc:`dashboard`. Compare a zero-cost trip
  with a trip that never happened.
* **Web services.** Read a response in :doc:`client`, query data in
  :doc:`tasks` and expose a record in :doc:`api`. Trace a missing ID
  from the database to the HTTP response.
* **Automation.** Plan destinations in :doc:`organizer`, then try
  :doc:`automation`. Consider which jobs could safely run at the same time
  if two inputs share a destination.

Run a lesson
------------

Projects 01–04 and 07 need only Python. For the full course, use **uv**
from the repository root. Skip the first command if you already have a
course environment. In new terminals, repeat only the activation step.

.. code-block:: shell

   uv venv --python 3.12
   source .venv/bin/activate
   uv pip install -r requirements.txt -r docs/requirements.txt

#. **Lesson** — Predict the output of ``example.py``. Run it to check your reasoning.
   Experiment with ``lab.py``. Pass ``--help`` to see the inputs. The
   labs use local data, so you can run them repeatedly.
#. **Project** — Implement one behavior in ``work.py``. For snippets marked
   ``>>>``, start ``python3`` and type the code after the prompt.
   Use ``exit()`` to return to the shell.
#. **Test** — Run the first test alone, then the full suite.

.. code-block:: shell

   python3 01_expenses/check.py -v Challenge.test_example
   python3 01_expenses/check.py -v

After you see ``OK``, try a new input and explain one design choice
in ``PROGRESS.md``. Use the first unfinished row to resume later.

Read a failure
--------------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Symptom
     - First thing to check
   * - NotImplementedError
     - The exercise still contains a starter stub. Replace it with your code.
   * - Expected a value, got None
     - Look for a missing return on the path the test took.
   * - ModuleNotFoundError
     - Activate the environment and check the interpreter with
       ``python3 -c "import sys; print(sys.executable)"``.
   * - Address already in use
     - Change the preview port from 8080 to 8081 in the README command.
       Keep port 8000 free for API practice.

Rebuild after editing
----------------------

Run ``python3 scripts/verify.py`` in a second terminal to rebuild the HTML, test the
interactive snippets and check the sample transcripts. Refresh the browser
afterward. The verification command leaves your exercise files alone.
