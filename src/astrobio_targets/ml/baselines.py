from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    f1_score,
    roc_auc_score,
)
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from astrobio_targets.ml.datasets import MlDataset


@dataclass(frozen=True)
class ModelRunResult:
    metrics: pd.DataFrame
    feature_importance: pd.DataFrame


def train_baselines(dataset: MlDataset, random_state: int = 12345) -> ModelRunResult:
    if len(dataset.features) < 4 or dataset.labels.nunique() < 2:
        return _fallback_metrics(dataset)

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=random_state)
    train_idx, test_idx = next(splitter.split(dataset.features, dataset.labels, dataset.groups))
    x_train, x_test = dataset.features.iloc[train_idx], dataset.features.iloc[test_idx]
    y_train, y_test = dataset.labels.iloc[train_idx], dataset.labels.iloc[test_idx]
    if y_train.nunique() < 2 or y_test.nunique() < 2:
        return _fallback_metrics(dataset)

    models = {
        "logistic_regression": make_pipeline(
            StandardScaler(),
            LogisticRegression(max_iter=1000, class_weight="balanced", random_state=random_state),
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=100,
            max_depth=4,
            class_weight="balanced",
            random_state=random_state,
        ),
        "gradient_boosting": GradientBoostingClassifier(random_state=random_state),
    }
    metric_rows = []
    importance_rows = []
    for name, model in models.items():
        model.fit(x_train, y_train)
        if hasattr(model, "predict_proba"):
            scores = model.predict_proba(x_test)[:, 1]
        else:
            scores = model.decision_function(x_test)
        predictions = (scores >= np.median(scores)).astype(int)
        metric_rows.append(_metrics_row(name, y_test, predictions, scores))
        importance_rows.extend(_importance_rows(name, model, dataset.feature_names, x_test, y_test))
    return ModelRunResult(
        metrics=pd.DataFrame(metric_rows),
        feature_importance=pd.DataFrame(importance_rows),
    )


def _metrics_row(
    model_name: str, y_true: pd.Series, predictions: np.ndarray, scores: np.ndarray
) -> dict:
    return {
        "model": model_name,
        "roc_auc": _safe_metric(roc_auc_score, y_true, scores),
        "pr_auc": _safe_metric(average_precision_score, y_true, scores),
        "f1": _safe_metric(f1_score, y_true, predictions),
        "balanced_accuracy": _safe_metric(balanced_accuracy_score, y_true, predictions),
    }


def _safe_metric(func, y_true: pd.Series, values: np.ndarray) -> float:
    try:
        return float(func(y_true, values))
    except ValueError:
        return float("nan")


def _importance_rows(
    model_name: str, model, feature_names: list[str], x_test: pd.DataFrame, y_test: pd.Series
) -> list[dict]:
    estimator = model.steps[-1][1] if hasattr(model, "steps") else model
    if hasattr(estimator, "feature_importances_"):
        importances = estimator.feature_importances_
    elif hasattr(estimator, "coef_"):
        importances = np.abs(estimator.coef_[0])
    else:
        baseline = _safe_metric(roc_auc_score, y_test, model.predict_proba(x_test)[:, 1])
        importances = []
        for column in feature_names:
            shuffled = x_test.copy()
            shuffled[column] = shuffled[column].sample(frac=1.0, random_state=42).to_numpy()
            score = _safe_metric(roc_auc_score, y_test, model.predict_proba(shuffled)[:, 1])
            importances.append(max(0.0, baseline - score))
    return [
        {"model": model_name, "feature": feature, "importance": float(importance)}
        for feature, importance in zip(feature_names, importances, strict=False)
    ]


def _fallback_metrics(dataset: MlDataset) -> ModelRunResult:
    rows = [
        {
            "model": "physical_heuristic",
            "roc_auc": float("nan"),
            "pr_auc": float(dataset.labels.mean()) if len(dataset.labels) else float("nan"),
            "f1": float("nan"),
            "balanced_accuracy": float("nan"),
        }
    ]
    importances = [
        {"model": "physical_heuristic", "feature": feature, "importance": 0.0}
        for feature in dataset.feature_names
    ]
    return ModelRunResult(metrics=pd.DataFrame(rows), feature_importance=pd.DataFrame(importances))
