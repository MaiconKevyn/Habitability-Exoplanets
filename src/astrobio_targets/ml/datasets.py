from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

FEATURE_COLUMNS = [
    "physical_interest_score",
    "observability_score",
    "data_quality_score",
    "uncertainty_penalty",
    "incident_flux_derived",
    "pl_rade_rearth",
    "pl_bmasse_mearth",
    "tsm",
    "sy_dist_pc",
]


@dataclass(frozen=True)
class MlDataset:
    features: pd.DataFrame
    labels: pd.Series
    groups: pd.Series
    feature_names: list[str]


def build_ml_dataset(frame: pd.DataFrame) -> MlDataset:
    label = (
        frame.get("hwc_conservative_match", pd.Series(False, index=frame.index)).astype(bool)
        | frame.get("hwc_optimistic_match", pd.Series(False, index=frame.index)).astype(bool)
    ).astype(int)
    selected = [column for column in FEATURE_COLUMNS if column in frame.columns]
    features = frame[selected].apply(pd.to_numeric, errors="coerce").fillna(0)
    groups = frame.get("hostname", pd.Series("", index=frame.index)).fillna("")
    return MlDataset(features=features, labels=label, groups=groups, feature_names=selected)
