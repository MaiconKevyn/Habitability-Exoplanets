PYTHON ?= ./.venv/bin/python
PIP ?= ./.venv/bin/pip
SOURCES ?= nea

.PHONY: setup test lint typecheck ingest validate features rank train explain report app frontend-data frontend-dev frontend-build reproduce

setup:
	$(PIP) install -e ".[dev]"

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m ruff check .

typecheck:
	$(PYTHON) -m mypy src/astrobio_targets

ingest:
	$(PYTHON) -m astrobio_targets.cli ingest --sources $(SOURCES)

validate:
	$(PYTHON) -m astrobio_targets.cli validate

features:
	$(PYTHON) -m astrobio_targets.cli features

rank:
	$(PYTHON) -m astrobio_targets.cli rank

train:
	$(PYTHON) -m astrobio_targets.cli train

explain:
	$(PYTHON) -m astrobio_targets.cli explain

report:
	$(PYTHON) -m astrobio_targets.cli report

app:
	$(PYTHON) -m streamlit run src/astrobio_targets/app/streamlit_app.py

frontend-data:
	$(PYTHON) scripts/export_frontend_data.py

frontend-dev: frontend-data
	cd frontend && npm run dev

frontend-build: frontend-data
	cd frontend && npm run build

reproduce: ingest validate features rank train explain report
