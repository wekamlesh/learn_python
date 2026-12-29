PYTHON ?= .venv/bin/python
PORT ?= 8080
SPHINX = $(PYTHON) -m sphinx -W --keep-going

.PHONY: docs docs-setup docs-test docs-serve verify
docs:
	$(SPHINX) -b html docs docs/_build/html

docs-setup:
	@test -x $(PYTHON) || uv venv --python python3 .venv
	uv pip install --python $(PYTHON) -r requirements.txt -r docs/requirements.txt

docs-test: docs
	$(SPHINX) -b doctest docs docs/_build/doctest

docs-serve: docs
	$(PYTHON) -m http.server $(PORT) --bind 127.0.0.1 --directory docs/_build/html

verify: docs-test
	$(PYTHON) scripts/check_lessons.py
	$(PYTHON) -m pytest -q 17_testing 25_service

.PHONY: package-test service
package-test:
	$(PYTHON) scripts/check_wheel.py

service:
	$(PYTHON) -m uvicorn service:app --app-dir 25_service --host 127.0.0.1 --port 8000
