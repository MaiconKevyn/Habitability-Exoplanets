from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from astrobio_targets.constants import FIGURES_DIR, MODELS_DIR, PROCESSED_DATA_DIR
from astrobio_targets.io import ensure_dir


def save_candidate_funnel_figure(
    counts: dict[str, int], path: Path = FIGURES_DIR / "candidate_funnel.png"
) -> Path:
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    labels = list(counts)
    values = [counts[label] for label in labels]
    ax.bar(labels, values, color="#365c8d")
    ax.set_ylabel("Planet rows")
    ax.set_title("Candidate Funnel")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_missingness_heatmap(
    frame: pd.DataFrame, path: Path = FIGURES_DIR / "missingness_heatmap.png"
) -> Path:
    ensure_dir(path.parent)
    columns = [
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
    missing = frame[[column for column in columns if column in frame]].isna().mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(missing.index, missing.values, color="#8c4b2f")
    ax.set_xlabel("Missing fraction")
    ax.set_title("Missingness by Required Feature")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_score_uncertainty_figure(
    ranked_path: Path = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet",
    path: Path = FIGURES_DIR / "score_uncertainty_top20.png",
) -> Path:
    ranked = pd.read_parquet(ranked_path).head(20).sort_values("rank", ascending=False)
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(9, 6))
    xerr = [
        ranked["final_priority_score_p50"] - ranked["final_priority_score_p05"],
        ranked["final_priority_score_p95"] - ranked["final_priority_score_p50"],
    ]
    ax.errorbar(
        ranked["final_priority_score_p50"], ranked["pl_name"], xerr=xerr, fmt="o", color="#2f6f4e"
    )
    ax.set_xlabel("Final priority score")
    ax.set_title("Top 20 Score Uncertainty")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_model_comparison_figure(
    metrics_path: Path = MODELS_DIR / "ml_metrics_v0.1.csv",
    path: Path = FIGURES_DIR / "model_comparison.png",
) -> Path:
    metrics = pd.read_csv(metrics_path) if metrics_path.exists() else pd.DataFrame()
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    if not metrics.empty and "balanced_accuracy" in metrics:
        ax.bar(metrics["model"], metrics["balanced_accuracy"].fillna(0), color="#515f7a")
        ax.tick_params(axis="x", rotation=25)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Balanced accuracy")
    ax.set_title("ML Baseline Comparison")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_feature_importance_figure(
    importance_path: Path = MODELS_DIR / "feature_importance_v0.1.csv",
    path: Path = FIGURES_DIR / "feature_importance.png",
) -> Path:
    importance = pd.read_csv(importance_path) if importance_path.exists() else pd.DataFrame()
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    if not importance.empty:
        top = importance.groupby("feature")["importance"].mean().sort_values().tail(10)
        ax.barh(top.index, top.values, color="#655a7c")
    ax.set_xlabel("Mean importance")
    ax.set_title("Feature Importance")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_ranking_sensitivity_figure(
    ranked_path: Path = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet",
    path: Path = FIGURES_DIR / "ranking_sensitivity.png",
) -> Path:
    ranked = pd.read_parquet(ranked_path).head(20)
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(
        ranked["physical_interest_score"],
        ranked["observability_score"],
        c=ranked["final_priority_score"],
    )
    ax.set_xlabel("Physical score")
    ax.set_ylabel("Observability score")
    ax.set_title("Ranking Sensitivity Surface Proxy")
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def save_dashboard_screenshot_placeholder(
    path: Path = FIGURES_DIR.parent / "dashboard_screenshot.png",
) -> Path:
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.axis("off")
    ax.text(
        0.05,
        0.85,
        "AstroBio Target Intelligence",
        fontsize=22,
        weight="bold",
        transform=ax.transAxes,
    )
    ax.text(
        0.05,
        0.72,
        "Ranked targets, filters, target cards, score uncertainty, and CSV export.",
        fontsize=12,
        transform=ax.transAxes,
    )
    ax.add_patch(plt.Rectangle((0.05, 0.15), 0.9, 0.45, fill=False, edgecolor="#334155", lw=2))
    ax.text(0.08, 0.5, "rank | planet | host | score | interval | caveats", fontsize=11)
    ax.text(
        0.08,
        0.41,
        "1    | top candidate | host | 0.xxx | p05-p95 | composite data",
        fontsize=10,
    )
    ax.text(
        0.08,
        0.32,
        "2    | next target   | host | 0.xxx | p05-p95 | missing mass",
        fontsize=10,
    )
    fig.tight_layout()
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path
