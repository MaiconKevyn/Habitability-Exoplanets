from __future__ import annotations

from pathlib import Path

import pandas as pd

from astrobio_targets.constants import MODELS_DIR, PROCESSED_DATA_DIR, REPORTS_DIR
from astrobio_targets.io import ensure_dir, markdown_table, write_text
from astrobio_targets.ml.baselines import train_baselines
from astrobio_targets.ml.datasets import build_ml_dataset

DEFAULT_RANKED_PATH = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet"


def run_training(
    ranked_path: Path = DEFAULT_RANKED_PATH,
    metrics_path: Path = MODELS_DIR / "ml_metrics_v0.1.csv",
    importance_path: Path = MODELS_DIR / "feature_importance_v0.1.csv",
    report_path: Path = REPORTS_DIR / "ml_baselines.md",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    frame = pd.read_parquet(ranked_path)
    dataset = build_ml_dataset(frame)
    result = train_baselines(dataset)
    ensure_dir(metrics_path.parent)
    result.metrics.to_csv(metrics_path, index=False)
    result.feature_importance.to_csv(importance_path, index=False)
    write_text(report_path, _ml_report(result.metrics, result.feature_importance))
    return result.metrics, result.feature_importance


def _ml_report(metrics: pd.DataFrame, importance: pd.DataFrame) -> str:
    top_features = (
        importance.groupby("feature")["importance"].mean().sort_values(ascending=False).head(10)
        if not importance.empty
        else pd.Series(dtype=float)
    )
    return f"""# ML Baselines

The models are weak-label baselines for comparison with the heuristic ranking.
They do not infer true habitability or life detection.

## Metrics

{markdown_table(metrics)}

## Mean Feature Importance

{markdown_table(top_features.reset_index(name="mean_importance"))}

## Leakage Guardrail

HWC benchmark flags are used only as labels and are excluded from model features.
"""
