# AstroBio Target Intelligence

AstroBio Target Intelligence is a reproducible Python toolkit for prioritizing
potentially temperate exoplanets around M/K stars for astrobiological and
atmospheric follow-up.

The project is a target-prioritization framework, not a habitability detector
and not a life-detection model. Its output should be read as a transparent
follow-up ranking based on public catalog data, observability proxies,
measurement uncertainty, data quality, and documented limitations.

## Scientific Direction

The intended scientific contribution is not another general exoplanet catalog.
The project is being developed as an uncertainty-aware and data-quality-aware
framework for prioritizing potentially temperate M/K-dwarf exoplanets for
atmospheric and astrobiological follow-up.

The publication-oriented roadmap is saved in
[`SCIENTIFIC_PLAN.md`](SCIENTIFIC_PLAN.md). It defines the core scientific
question, intended novelty, experiments, ablations, ranking-disagreement
analysis, and paper structure.

## What This Repository Delivers

- Installable package: `astrobio_targets`
- CLI entrypoint: `astrobio-targets`
- Reproducible Make targets for setup, validation, ranking, reports, and app launch
- NASA Exoplanet Archive `pscomppars` TAP ingestion with saved ADQL query
- Raw cache under `data/raw/nea/` and provenance manifests under `data/manifests/`
- Normalized catalog under `data/interim/`
- Candidate sample, features, final targets, and ranked targets under `data/processed/`
- PHL/HWC-style weak benchmark matching against the bundled PHL catalog
- Physical, observability, data-quality, uncertainty, and ranking metrics
- Weak-label ML baseline reports and feature-importance summaries
- Streamlit dashboard for local exploration
- Next.js frontend for professional public-facing exploration
- Frontend-ready JSON artifacts and manifest under `frontend/public/data/`
- Publication-oriented scientific plan in `SCIENTIFIC_PLAN.md`
- Documentation, dataset card, release notes, figures, and preprint draft

Legacy exploratory scripts remain in `src/data_loader.py`, `src/visualizations.py`,
and `src/main.py` for continuity with the original PHL analysis. The current MVP
pipeline lives under `src/astrobio_targets/`.

## Pipeline

```text
NASA Exoplanet Archive pscomppars
        |
        v
raw cache + provenance manifest
        |
        v
unit normalization + quality flags
        |
        v
PHL/HWC-style benchmark matching
        |
        v
M/K-star potentially temperate candidate funnel
        |
        v
physical + observability metrics
        |
        v
explainable ranking + uncertainty intervals
        |
        +--> processed datasets
        +--> ranked target CSV
        +--> reports and figures
        +--> ML baseline comparison
        +--> Streamlit dashboard
        +--> frontend JSON + Next.js app
        +--> preprint draft
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
make setup
```

Equivalent direct command:

```bash
./.venv/bin/pip install -e ".[dev]"
```

## Commands

```bash
make test
make lint
make typecheck
make ingest SOURCES=nea
make validate
make features
make rank
make train
make explain
make report
make reproduce
make app
make frontend-data
make frontend-dev
make frontend-build
```

CLI equivalents:

```bash
astrobio-targets --help
astrobio-targets ingest --sources nea
astrobio-targets validate
astrobio-targets features
astrobio-targets rank
astrobio-targets train
astrobio-targets explain
astrobio-targets report
astrobio-targets reproduce
```

`make ingest SOURCES=nea` downloads NASA `pscomppars` when no cache is present.
If a cached Parquet file exists, the adapter loads it without touching the
network unless `--force` is passed.

`make reproduce` rebuilds validation, features, ranking, ML baseline reports,
explainability, figures, docs, and the paper draft from cached/raw source data.

`make frontend-data` exports `reports/ranked_targets_v0.1.csv` into
browser-ready JSON and a manifest. `make frontend-dev` starts the Next.js app
after regenerating those artifacts. `make frontend-build` regenerates the
artifacts and runs the production Next.js build.

## Main Outputs

```text
data/processed/targets_v0.1.parquet
data/processed/targets_v0.1.csv
data/processed/ranked_targets_v0.1.parquet
reports/ranked_targets_v0.1.csv
reports/top20_target_cards.md
reports/summary_v0.1.md
reports/data_quality.md
reports/candidate_funnel.md
reports/uncertainty_analysis.md
reports/ml_baselines.md
reports/explainability.md
reports/audit_notes.md
reports/research_notes.md
paper/preprint_draft.md
```

Additional supporting outputs include:

```text
docs/
reports/figures/
models/ml_metrics_v0.1.csv
models/feature_importance_v0.1.csv
data/manifests/nea_pscomppars_manifest.json
data/manifests/final_manifest_v0.1.json
frontend/public/data/targets_v0.1.json
frontend/public/data/manifest.json
SCIENTIFIC_PLAN.md
CITATION.cff
DATASET_CARD.md
RELEASE_NOTES.md
```

## Current Generated Snapshot

The current pipeline snapshot generated:

- 237 ranked broad M/K potentially temperate targets
- Top target: `Teegarden's Star b`
- 8 report figures
- no missing required outputs in `data/manifests/final_manifest_v0.1.json`

These numbers reflect the current cached source data and may change if the NASA
archive query is refreshed.

## Data Provenance

The NASA ingestion stage writes:

```text
data/manifests/nea_pscomppars_manifest.json
```

The manifest records source, TAP endpoint, saved query, download timestamp,
output path, SHA-256 checksum, schema version, row count, column count, and
citation note. Queries are stored in `queries/` so downloaded data can be traced
back to the exact ADQL used.

The final reproduction manifest is:

```text
data/manifests/final_manifest_v0.1.json
```

It records key generated datasets, reports, figures, and checksums.

## Dashboard

### Streamlit

Run:

```bash
make app
```

The dashboard reads the generated ranking files and does not need to download
data during exploration. It supports filtering ranked targets, inspecting a top
target card, plotting score relationships, and exporting the filtered table.

### Professional Web UI

Run:

```bash
make frontend-data
cd frontend
npm install
npm run dev
```

The Next.js frontend presents the project as an astronomy-themed scientific
explorer. It includes dataset status, a ranked target board, URL-synced filters,
target detail cards, score decomposition, candidate funnel visualization,
quality flags, a methodology panel, JSON export, and a lazy-loaded Three.js
stellar map.

The Python pipeline remains the source of truth. The frontend loads
`frontend/public/data/targets_v0.1.json` and `frontend/public/data/manifest.json`
and does not recompute the scientific ranking in the browser.

## Validation

The current implementation is covered by tests for:

- package and CLI smoke checks
- NASA TAP parsing, cache behavior, and manifest generation
- PHL/HWC-style benchmark matching
- unit normalization and quality flags
- M/K candidate filtering
- Earth/Sun physical metric sanity checks
- TSM missing-input behavior
- uncertainty reproducibility
- explainable ranking output
- ML dataset leakage guardrails
- legacy PHL loaders and plots
- frontend data export
- frontend filtering utilities
- Next.js production build
- Playwright dashboard smoke checks, responsive checks, and desktop canvas check

Recommended verification before publishing changes:

```bash
make test
make lint
make typecheck
make reproduce
./.venv/bin/python -m pytest tests/test_frontend_export.py -q
cd frontend
npm run lint
npm run test:run
npm run build
npm run playwright
```

## Scientific Guardrails

This project avoids claims that a planet is habitable or contains life.

Important limitations:

- `pscomppars` is a composite table and may combine values from multiple references.
- PHL/HWC-style flags are weak external benchmarks, not ground truth.
- Missing mass, radius, stellar radius, and magnitude data affect ranking quality.
- TSM/ESM are observability proxies, not biological indicators.
- The final score is an auditable prioritization heuristic, not a physical truth.

Use terms such as "potentially temperate", "follow-up priority", and
"astrobiological interest score" when interpreting outputs.
