from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from astrobio_targets.constants import (
    DATA_DIR,
    FIGURES_DIR,
    INTERIM_DATA_DIR,
    MODELS_DIR,
    PROCESSED_DATA_DIR,
    REPORTS_DIR,
)
from astrobio_targets.data.hwc import build_hwc_overlap
from astrobio_targets.data.nea import DEFAULT_RAW_DIR, fetch_pscomppars
from astrobio_targets.features.habitability import build_candidate_funnel
from astrobio_targets.features.observability import add_observability_metrics
from astrobio_targets.features.planetary import add_physical_metrics
from astrobio_targets.features.uncertainty import add_score_uncertainty
from astrobio_targets.io import ensure_dir, markdown_table, write_text
from astrobio_targets.ml.explain import write_explainability_report
from astrobio_targets.ml.train import run_training
from astrobio_targets.provenance import sha256_file, write_json
from astrobio_targets.ranking.scoring import rank_targets
from astrobio_targets.ranking.stability import add_rank_stability
from astrobio_targets.reports.figures import (
    save_candidate_funnel_figure,
    save_dashboard_screenshot_placeholder,
    save_feature_importance_figure,
    save_missingness_heatmap,
    save_model_comparison_figure,
    save_ranking_sensitivity_figure,
    save_score_uncertainty_figure,
)
from astrobio_targets.reports.manuscript import write_preprint_draft, write_scientific_docs
from astrobio_targets.reports.tables import top20_cards_markdown
from astrobio_targets.validation.quality_flags import add_quality_flags, missingness_by_group
from astrobio_targets.validation.ranges import range_issue_summary
from astrobio_targets.validation.units import normalize_nea_pscomppars

NORMALIZED_PATH = INTERIM_DATA_DIR / "normalized_catalog.parquet"
CANDIDATE_PATH = PROCESSED_DATA_DIR / "candidate_sample_v0.1.parquet"
FEATURES_PATH = PROCESSED_DATA_DIR / "features_v0.1.parquet"
FEATURES_UNCERTAINTY_PATH = PROCESSED_DATA_DIR / "features_uncertainty_v0.1.parquet"
RANKED_PATH = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet"
TARGETS_PARQUET_PATH = PROCESSED_DATA_DIR / "targets_v0.1.parquet"
TARGETS_CSV_PATH = PROCESSED_DATA_DIR / "targets_v0.1.csv"
RANKED_CSV_PATH = REPORTS_DIR / "ranked_targets_v0.1.csv"


def run_validate() -> Path:
    result = fetch_pscomppars(force=False)
    normalized = normalize_nea_pscomppars(result.frame)
    normalized = build_hwc_overlap(normalized).frame
    normalized = add_quality_flags(normalized)
    ensure_dir(NORMALIZED_PATH.parent)
    normalized.to_parquet(NORMALIZED_PATH, index=False)
    _write_data_quality_report(normalized)
    return NORMALIZED_PATH


def run_features() -> Path:
    frame = pd.read_parquet(NORMALIZED_PATH if NORMALIZED_PATH.exists() else run_validate())
    features = add_physical_metrics(frame)
    features = add_observability_metrics(features)
    features = add_quality_flags(features)
    funnel = build_candidate_funnel(features)
    ensure_dir(PROCESSED_DATA_DIR)
    funnel.broad.to_parquet(CANDIDATE_PATH, index=False)
    funnel.broad.to_parquet(FEATURES_PATH, index=False)
    save_candidate_funnel_figure(funnel.counts)
    _write_candidate_funnel_report(funnel.counts)
    return FEATURES_PATH


def run_rank() -> Path:
    features = pd.read_parquet(FEATURES_PATH if FEATURES_PATH.exists() else run_features())
    ranked = rank_targets(features)
    ranked = add_score_uncertainty(ranked, samples=1000, seed=12345)
    ranked = add_rank_stability(ranked)
    ranked = ranked.sort_values("final_priority_score_p50", ascending=False).reset_index(drop=True)
    ranked["rank"] = range(1, len(ranked) + 1)
    ensure_dir(PROCESSED_DATA_DIR)
    ensure_dir(REPORTS_DIR)
    ranked.to_parquet(FEATURES_UNCERTAINTY_PATH, index=False)
    ranked.to_parquet(RANKED_PATH, index=False)
    ranked.to_parquet(TARGETS_PARQUET_PATH, index=False)
    ranked.to_csv(TARGETS_CSV_PATH, index=False)
    ranked.to_csv(RANKED_CSV_PATH, index=False)
    write_text(REPORTS_DIR / "top20_target_cards.md", top20_cards_markdown(ranked))
    _write_uncertainty_report(ranked)
    return RANKED_PATH


def run_train() -> Path:
    run_training(RANKED_PATH if RANKED_PATH.exists() else run_rank())
    return MODELS_DIR / "ml_metrics_v0.1.csv"


def run_explain() -> Path:
    if not RANKED_PATH.exists():
        run_rank()
    if not (MODELS_DIR / "feature_importance_v0.1.csv").exists():
        run_train()
    write_explainability_report()
    return REPORTS_DIR / "explainability.md"


def run_report() -> Path:
    if not RANKED_PATH.exists():
        run_rank()
    if not (MODELS_DIR / "ml_metrics_v0.1.csv").exists():
        run_train()
    if not (REPORTS_DIR / "explainability.md").exists():
        run_explain()
    ranked = pd.read_parquet(RANKED_PATH)
    save_missingness_heatmap(pd.read_parquet(NORMALIZED_PATH))
    save_score_uncertainty_figure()
    save_model_comparison_figure()
    save_feature_importance_figure()
    save_ranking_sensitivity_figure()
    save_dashboard_screenshot_placeholder()
    write_scientific_docs()
    write_preprint_draft()
    _write_original_goal_outputs(ranked)
    _write_research_notes(ranked)
    _write_release_files()
    _write_final_manifest()
    return REPORTS_DIR / "summary_v0.1.md"


def run_reproduce() -> Path:
    fetch_pscomppars(force=False)
    run_validate()
    run_features()
    run_rank()
    run_train()
    run_explain()
    return run_report()


def _write_data_quality_report(frame: pd.DataFrame) -> None:
    required = [
        "pl_rade_rearth",
        "pl_bmasse_mearth",
        "pl_insol_searth",
        "pl_eqt_k",
        "st_teff_k",
        "st_rad_rsun",
        "st_mass_msun",
        "sy_dist_pc",
        "sy_jmag",
    ]
    missing_by_detection = missingness_by_group(frame, "discoverymethod", required)
    range_issues = range_issue_summary(frame)
    write_text(
        REPORTS_DIR / "data_quality.md",
        f"""# Data Quality

Rows: {len(frame)}

## Missingness by Detection Method

{markdown_table(missing_by_detection.head(30))}

## Physical Range Checks

{markdown_table(range_issues)}

No row is removed during validation. Missingness and range concerns are carried
forward as flags and score penalties.
""",
    )
    missing_by_detection.to_csv(REPORTS_DIR / "missingness_by_detection.csv", index=False)


def _write_candidate_funnel_report(counts: dict[str, int]) -> None:
    table = pd.DataFrame([{"stage": key, "row_count": value} for key, value in counts.items()])
    write_text(
        REPORTS_DIR / "candidate_funnel.md",
        f"""# Candidate Funnel

The funnel applies configurable M/K-star and potentially temperate screening.
The broad sample is used for MVP ranking; conservative and exploratory counts
are retained for interpretation.

{markdown_table(table)}

The filters are operational screening rules, not climate truth.
""",
    )


def _write_uncertainty_report(ranked: pd.DataFrame) -> None:
    top = ranked[
        [
            "rank",
            "pl_name",
            "final_priority_score_p50",
            "final_priority_score_p05",
            "final_priority_score_p95",
            "rank_std",
            "top_k_stability",
        ]
    ].head(20)
    write_text(
        REPORTS_DIR / "uncertainty_analysis.md",
        f"""# Uncertainty Analysis

Score intervals are generated with deterministic Monte Carlo sampling using
measurement-uncertainty proxies. Missing uncertainties reduce data quality and
widen intervals.

{markdown_table(top)}
""",
    )


def _write_research_notes(ranked: pd.DataFrame) -> None:
    write_text(
        REPORTS_DIR / "research_notes.md",
        f"""# Research Notes

## Figure Interpretation

- `candidate_funnel.png`: shows how many confirmed planets remain after M/K-star
  and temperate screening.
- `habitability_distribution.png`: shows original PHL class imbalance before
  any balancing.
- `phl_missingness_heatmap.png`: shows missingness in the original PHL analysis
  fields.
- `missingness_heatmap.png`: shows which fields most limit interpretation.
- `score_uncertainty_top20.png`: shows which top targets are stable versus uncertain.
- `model_comparison.png`: compares weak-label ML baselines against transparent features.
- `feature_importance.png`: summarizes which features dominate the weak-label models.
- `ranking_sensitivity.png`: compares physical and observability score balance.

## Current Findings

The top-ranked sample contains {len(ranked)} broad M/K potentially temperate
targets. Results should be interpreted as follow-up priorities, not confirmed
habitability.

## Limitations

The NASA composite table can mix references, the PHL/HWC benchmark is a weak
external comparison, and missing mass/radius/stellar properties remain important
sources of uncertainty.
""",
    )


def _write_original_goal_outputs(ranked: pd.DataFrame) -> None:
    phl_path = DATA_DIR / "phl_exoplanet_catalog_2019.csv"
    if not phl_path.exists():
        return
    phl = pd.read_csv(phl_path)
    analysis_columns = [
        "P_HABITABLE",
        "P_ESI",
        "P_DETECTION",
        "P_YEAR",
        "S_TYPE_TEMP",
        "P_MASS",
        "P_RADIUS",
        "P_ECCENTRICITY",
        "P_FLUX",
        "P_TEMP_EQUIL",
        "P_HABZONE_CON",
        "P_HABZONE_OPT",
    ]
    available = [column for column in analysis_columns if column in phl]
    phl[available].isna().mean().rename("missing_fraction").to_csv(
        REPORTS_DIR / "phl_missingness_by_variable.csv"
    )
    if "P_DETECTION" in phl:
        phl.groupby("P_DETECTION")[available].apply(lambda group: group.isna().mean()).to_csv(
            REPORTS_DIR / "phl_missingness_by_detection.csv"
        )
    if "P_HABITABLE" in phl:
        phl.groupby("P_HABITABLE")[available].apply(lambda group: group.isna().mean()).to_csv(
            REPORTS_DIR / "phl_missingness_by_habitability.csv"
        )
        proportions = _class_proportions_with_ci(phl["P_HABITABLE"])
        proportions.to_csv(REPORTS_DIR / "phl_habitability_class_proportions.csv", index=False)

    effect_columns = [
        column for column in ["P_ESI", "P_MASS", "P_RADIUS", "P_ECCENTRICITY"] if column in phl
    ]
    if effect_columns and "P_HABITABLE" in phl:
        phl.groupby("P_HABITABLE")[effect_columns].agg(["count", "mean", "median", "std"]).to_csv(
            REPORTS_DIR / "phl_effect_size_summary.csv"
        )

    comparison = pd.DataFrame(
        [
            {"sample": "phl_original", "row_count": len(phl)},
            {"sample": "ranked_analysis_ready", "row_count": len(ranked)},
        ]
    )
    comparison.to_csv(REPORTS_DIR / "analysis_sample_comparison.csv", index=False)
    ranked[["pl_name", "hostname", "hwc_conservative_match", "hwc_optimistic_match"]].to_csv(
        INTERIM_DATA_DIR / "phl_nasa_matches.csv",
        index=False,
    )
    _save_phl_figures(phl, available)

    proportions_table = "Not available"
    proportions_path = REPORTS_DIR / "phl_habitability_class_proportions.csv"
    if proportions_path.exists():
        proportions_table = markdown_table(pd.read_csv(proportions_path))
    write_text(
        REPORTS_DIR / "phl_statistical_summaries.md",
        f"""# PHL Statistical Summaries

These summaries preserve the original PHL class counts and avoid interpreting
oversampling as new evidence.

## Habitability Class Proportions

{proportions_table}

## Original vs Analysis-Ready Sample

{markdown_table(comparison)}

Effect-size summaries are saved to `reports/phl_effect_size_summary.csv`.
Sensitivity to missing-value filtering is represented by the comparison between
the full PHL catalog and the ranked analysis-ready sample.
""",
    )


def _class_proportions_with_ci(series: pd.Series) -> pd.DataFrame:
    counts = series.value_counts(dropna=False).sort_index()
    total = int(counts.sum())
    rows = []
    for value, count in counts.items():
        proportion = count / total
        half_width = 1.96 * np.sqrt((proportion * (1 - proportion)) / total)
        rows.append(
            {
                "class": value,
                "count": int(count),
                "proportion": proportion,
                "ci95_low": max(0.0, proportion - half_width),
                "ci95_high": min(1.0, proportion + half_width),
            }
        )
    return pd.DataFrame(rows)


def _save_phl_figures(phl: pd.DataFrame, available_columns: list[str]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    if "P_HABITABLE" in phl:
        counts = phl["P_HABITABLE"].value_counts(normalize=True).sort_index()
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(counts.index.astype(str), counts.values, color="#2f5d7c")
        ax.set_xlabel("P_HABITABLE class")
        ax.set_ylabel("Original proportion")
        ax.set_title("PHL Habitability Class Distribution")
        fig.tight_layout()
        fig.savefig(FIGURES_DIR / "habitability_distribution.png", dpi=160)
        plt.close(fig)
    missing = phl[available_columns].isna().mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(missing.index, missing.values, color="#7a4f34")
    ax.set_xlabel("Missing fraction")
    ax.set_title("PHL Missingness by Analysis Variable")
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / "phl_missingness_heatmap.png", dpi=160)
    plt.close(fig)


def _write_release_files() -> None:
    write_text(
        Path("CITATION.cff"),
        """cff-version: 1.2.0
message: "If you use this software or dataset, cite the repository and the NASA Exoplanet Archive."
title: "AstroBio Target Intelligence"
version: "0.1.0"
date-released: "2026-05-12"
authors:
  - family-names: "AstroBio Target Intelligence contributors"
""",
    )
    write_text(
        Path("DATASET_CARD.md"),
        """# Dataset Card

## Dataset

`data/processed/targets_v0.1.parquet` and `.csv` contain potentially temperate
M/K-star follow-up priorities generated from public catalog data.

## Intended Use

Transparent target prioritization and research planning.

## Out-of-Scope Use

Claims of confirmed habitability, life detection, or atmospheric composition.
""",
    )
    write_text(
        Path("RELEASE_NOTES.md"),
        """# Release Notes v0.1

- Reproducible NASA Exoplanet Archive ingestion with provenance manifest.
- PHL/HWC-style weak benchmark matching.
- Normalized target dataset and explainable ranking.
- Uncertainty, ML baseline, explainability, dashboard, docs, and preprint draft.
""",
    )


def _write_final_manifest() -> None:
    outputs = [
        TARGETS_PARQUET_PATH,
        TARGETS_CSV_PATH,
        RANKED_CSV_PATH,
        REPORTS_DIR / "summary_v0.1.md",
        REPORTS_DIR / "top20_target_cards.md",
        REPORTS_DIR / "ml_baselines.md",
        REPORTS_DIR / "explainability.md",
        REPORTS_DIR / "uncertainty_analysis.md",
        REPORTS_DIR / "dashboard_screenshot.png",
        Path("paper/preprint_draft.md"),
    ]
    payload = {
        "schema_version": "0.1",
        "raw_cache_files": [str(path) for path in sorted(DEFAULT_RAW_DIR.glob("*.parquet"))],
        "outputs": [
            {
                "path": str(path),
                "exists": path.exists(),
                "checksum_sha256": sha256_file(path) if path.exists() and path.is_file() else None,
            }
            for path in outputs
        ],
        "figures": [str(path) for path in sorted(FIGURES_DIR.glob("*.png"))],
    }
    write_json(DATA_DIR / "manifests" / "final_manifest_v0.1.json", payload)
