from __future__ import annotations

from pathlib import Path

import pandas as pd

from astrobio_targets.constants import DOCS_DIR, PAPER_DIR, PROCESSED_DATA_DIR, REPORTS_DIR
from astrobio_targets.io import write_text


def write_scientific_docs(
    ranked_path: Path = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet",
) -> None:
    ranked = pd.read_parquet(ranked_path)
    write_text(
        DOCS_DIR / "data_sources.md",
        """# Data Sources

- NASA Exoplanet Archive `pscomppars`: primary confirmed-exoplanet table.
- Bundled PHL Exoplanet Catalog 2019: local HWC-style benchmark flags.
- All downloaded NASA data are cached under `data/raw/nea/` with a provenance manifest.
""",
    )
    write_text(
        DOCS_DIR / "methodology.md",
        """# Methodology

The pipeline normalizes NASA composite parameters, attaches weak benchmark
flags from the bundled PHL catalog, filters M/K-star potentially temperate
targets, computes physical and observability metrics, propagates score
uncertainty, and creates an explainable ranking.
""",
    )
    write_text(
        DOCS_DIR / "metrics.md",
        """# Metrics

- Incident flux: `L_star / a^2` in Earth units when catalog flux is absent.
- Equilibrium temperature: flux-scaled blackbody proxy with configurable Bond albedo.
- Density, surface gravity, and escape velocity: Earth-relative mass/radius formulas.
- TSM: proportional transmission spectroscopy metric proxy, null when essential inputs are absent.
- Final score: configurable weighted sum of physical, observability, data
  quality, and uncertainty terms.
""",
    )
    write_text(
        DOCS_DIR / "limitations.md",
        """# Limitations

This project prioritizes follow-up targets; it does not infer habitability or
life. `pscomppars` can mix values from multiple references, missingness is
substantial for some physical fields, and PHL/HWC-style labels are weak
benchmarks rather than scientific ground truth.
""",
    )
    write_text(
        DOCS_DIR / "reproducibility.md",
        """# Reproducibility

Run `make setup` followed by `make reproduce`. The pipeline uses cached raw
NASA data when available, saved ADQL queries, generated manifests, versioned
processed datasets, and deterministic random seeds for uncertainty and ML steps.
""",
    )
    write_text(
        DOCS_DIR / "dashboard.md",
        """# Dashboard

Run `make app` to open the Streamlit target explorer. The app reads generated
ranking files and does not need to download source data during exploration.
""",
    )
    write_text(
        DOCS_DIR / "api.md",
        """# API

Primary package modules:

- `astrobio_targets.data.nea`: NASA Exoplanet Archive ingestion and cache.
- `astrobio_targets.data.hwc`: PHL/HWC-style weak benchmark matching.
- `astrobio_targets.validation`: unit normalization and quality flags.
- `astrobio_targets.features`: physical, habitability, observability, and uncertainty features.
- `astrobio_targets.ranking`: explainable scoring and stability.
- `astrobio_targets.ml`: weak-label baselines and explainability.
- `astrobio_targets.pipeline`: reproducible end-to-end orchestration.
""",
    )
    write_text(
        DOCS_DIR / "data_dictionary.md",
        _data_dictionary(),
    )
    write_text(
        REPORTS_DIR / "summary_v0.1.md",
        f"""# Summary v0.1

- Ranked targets: {len(ranked)}
- Top target: {ranked.iloc[0]["pl_name"] if len(ranked) else "none"}
- Output dataset: `data/processed/targets_v0.1.parquet`
- Ranking table: `reports/ranked_targets_v0.1.csv`

All results are descriptive target-prioritization outputs.
""",
    )


def write_preprint_draft() -> None:
    write_text(
        PAPER_DIR / "preprint_draft.md",
        """# Uncertainty-Aware Prioritization of Potentially Temperate M/K-Star Exoplanets

## Abstract

We present a reproducible Python framework for prioritizing potentially
temperate exoplanets around M/K stars for astrobiological and atmospheric
follow-up. The framework combines public catalog data, physical screening,
observability proxies, data-quality flags, uncertainty intervals, weak external
benchmarks, and classical ML baselines. It does not claim habitability or life
detection.

## 1. Introduction

Target prioritization is a practical bottleneck in exoplanet follow-up. Public
catalogs provide useful but incomplete and heterogeneous measurements.

## 2. Data Sources

The MVP uses NASA Exoplanet Archive `pscomppars` and the bundled PHL Exoplanet
Catalog 2019 as a weak benchmark source.

## 3. Candidate Selection

Candidates are screened for M/K host stars and potentially temperate flux or
equilibrium-temperature ranges.

## 4. Physical and Observational Metrics

The pipeline computes incident flux, equilibrium temperature, density, surface
gravity, escape velocity, TSM/ESM proxies, and data quality metrics.

## 5. Uncertainty Propagation

Score intervals are generated with deterministic Monte Carlo sampling around
measurement-uncertainty proxies.

## 6. Ranking Framework

The final score is an auditable weighted combination of physical interest,
observability, data quality, and uncertainty.

## 7. Machine Learning Baselines

Logistic regression, random forest, and gradient boosting are used only as
comparative weak-label baselines.

## 8. Results

Generated tables in `reports/` list ranked targets, top-20 cards, model metrics,
feature importance, and uncertainty summaries.

## 9. Discussion

The ranking is designed for transparency and follow-up triage, not truth claims.

## 10. Limitations

Composite catalog values, missing measurements, weak labels, and configurable
weights limit interpretation.

## 11. Reproducibility and Data Availability

Run `make reproduce` to regenerate datasets, reports, figures, and the draft.

## 12. Conclusion

The framework makes astrobiological target prioritization more transparent,
auditable, and extensible.
""",
    )
    write_text(
        PAPER_DIR / "references.bib",
        """@misc{nasa_exoplanet_archive,
  title = {NASA Exoplanet Archive},
  year = {2026},
  note = {Accessed via TAP pscomppars query}
}

@article{kempton2018tsm,
  title = {A Framework for Prioritizing TESS Planetary Candidates for Atmospheric Characterization},
  author = {Kempton, Eliza M.-R. and others},
  journal = {Publications of the Astronomical Society of the Pacific},
  year = {2018}
}
""",
    )


def _data_dictionary() -> str:
    return """# Data Dictionary

| Field | Meaning | Type |
|---|---|---|
| `pl_name` | Planet name | Imported |
| `hostname` | Host-star name | Imported |
| `pl_rade_rearth` | Planet radius in Earth radii | Imported/normalized |
| `pl_bmasse_mearth` | Planet mass in Earth masses | Imported/normalized |
| `pl_insol_searth` | Catalog incident flux in Earth units | Imported |
| `incident_flux_derived` | Preferred incident flux, catalog or derived | Derived |
| `equilibrium_temperature_derived_k` | Preferred equilibrium temperature proxy | Imported/derived |
| `st_spectype` | Stellar spectral type | Imported |
| `st_teff_k` | Stellar effective temperature in Kelvin | Imported |
| `hwc_conservative_match` | Weak PHL/HWC-style conservative benchmark flag | Benchmark |
| `hwc_optimistic_match` | Weak PHL/HWC-style optimistic benchmark flag | Benchmark |
| `physical_interest_score` | Physical target-priority component | Derived |
| `observability_score` | Observability target-priority component | Derived |
| `data_quality_score` | Completeness and uncertainty component | Derived |
| `final_priority_score` | Weighted final follow-up priority score | Derived |
"""
