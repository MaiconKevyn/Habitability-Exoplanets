from __future__ import annotations

import numpy as np
import pandas as pd

from astrobio_targets.ranking.weights import load_ranking_weights


def robust_score(series: pd.Series, higher_is_better: bool = True) -> pd.Series:
    values = pd.to_numeric(series, errors="coerce")
    if values.notna().sum() == 0:
        return pd.Series(0.0, index=series.index)
    lower = values.quantile(0.05)
    upper = values.quantile(0.95)
    if upper == lower:
        scaled = pd.Series(0.5, index=series.index)
    else:
        scaled = ((values - lower) / (upper - lower)).clip(0, 1)
    if not higher_is_better:
        scaled = 1 - scaled
    return scaled.fillna(0)


def rank_targets(frame: pd.DataFrame, weights: dict[str, float] | None = None) -> pd.DataFrame:
    output = frame.copy()
    selected_weights = load_ranking_weights() if weights is None else weights

    flux = pd.to_numeric(output.get("incident_flux_derived", np.nan), errors="coerce")
    radius = pd.to_numeric(output.get("pl_rade_rearth", np.nan), errors="coerce")
    mass = pd.to_numeric(output.get("pl_bmasse_mearth", np.nan), errors="coerce")
    flux_score = (1 - (np.log10(flux.clip(lower=1e-4)) - 0).abs() / 1.0).clip(0, 1)
    radius_score = (1 - ((radius - 1.5).abs() / 4.0)).clip(0, 1)
    mass_score = (1 - ((np.log10(mass.clip(lower=0.05)) - np.log10(3)).abs() / 2.0)).clip(0, 1)
    output["physical_interest_score"] = (
        pd.concat([flux_score, radius_score, mass_score], axis=1).mean(axis=1).fillna(0)
    )

    tsm_score = robust_score(output.get("tsm", pd.Series(np.nan, index=output.index)))
    distance_score = robust_score(
        output.get("sy_dist_pc", pd.Series(np.nan, index=output.index)),
        higher_is_better=False,
    )
    output["observability_score"] = pd.concat([tsm_score, distance_score], axis=1).mean(axis=1)
    output["uncertainty_penalty"] = (
        pd.to_numeric(
            output.get("measurement_uncertainty_fraction", pd.Series(0.25, index=output.index)),
            errors="coerce",
        )
        .fillna(0.25)
        .clip(0, 1)
    )
    if "data_quality_score" not in output:
        output["data_quality_score"] = 0.5

    output["final_priority_score"] = (
        selected_weights["physical"] * output["physical_interest_score"]
        + selected_weights["observability"] * output["observability_score"]
        + selected_weights["quality"] * output["data_quality_score"]
        - selected_weights["uncertainty"] * output["uncertainty_penalty"]
    ).clip(0, 1)
    output["why_ranked_high"] = output.apply(_why_high, axis=1)
    output["why_ranked_low_or_uncertain"] = output.apply(_why_low, axis=1)
    output["dominant_positive_features"] = output.apply(_positive_features, axis=1)
    output["dominant_negative_features"] = output.apply(_negative_features, axis=1)
    output["data_caveats"] = output.apply(_data_caveats, axis=1)
    output = output.sort_values(
        ["final_priority_score", "physical_interest_score", "observability_score"],
        ascending=False,
    ).reset_index(drop=True)
    output.insert(0, "rank", range(1, len(output) + 1))
    return output


def _why_high(row: pd.Series) -> str:
    reasons = []
    if row.get("physical_interest_score", 0) >= 0.6:
        reasons.append("temperate-size/flux physical profile")
    if row.get("observability_score", 0) >= 0.6:
        reasons.append("strong relative observability")
    if row.get("data_quality_score", 0) >= 0.7:
        reasons.append("comparatively complete data")
    return "; ".join(reasons) or "balanced but not dominant on any single metric"


def _why_low(row: pd.Series) -> str:
    reasons = []
    if row.get("uncertainty_penalty", 0) >= 0.5:
        reasons.append("wide or missing measurement uncertainties")
    if row.get("data_quality_score", 1) < 0.5:
        reasons.append("limited data completeness")
    if row.get("physical_interest_score", 1) < 0.3:
        reasons.append("weak physical interest score")
    return "; ".join(reasons) or "no major low-rank caveat"


def _positive_features(row: pd.Series) -> str:
    features = []
    for column in ["physical_interest_score", "observability_score", "data_quality_score"]:
        if row.get(column, 0) >= 0.6:
            features.append(column)
    return ", ".join(features)


def _negative_features(row: pd.Series) -> str:
    features = []
    if row.get("uncertainty_penalty", 0) >= 0.5:
        features.append("uncertainty_penalty")
    if row.get("data_quality_score", 1) < 0.5:
        features.append("data_quality_score")
    return ", ".join(features)


def _data_caveats(row: pd.Series) -> str:
    caveats = []
    if row.get("missing_mass_flag", False):
        caveats.append("missing mass data")
    if row.get("missing_radius_flag", False):
        caveats.append("missing radius data")
    if row.get("multi_reference_composite_flag", False):
        caveats.append("pscomppars multi-reference composite data")
    if row.get("low_provenance_confidence_flag", False):
        caveats.append("low provenance confidence")
    return "; ".join(caveats) or "no major data caveat"
