from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from astrobio_targets.constants import DATA_DIR, INTERIM_DATA_DIR, REPORTS_DIR
from astrobio_targets.io import ensure_parent, write_text

DEFAULT_PHL_PATH = DATA_DIR / "phl_exoplanet_catalog_2019.csv"
DEFAULT_HWC_NORMALIZED_PATH = INTERIM_DATA_DIR / "hwc_normalized.parquet"
DEFAULT_HWC_OVERLAP_REPORT = REPORTS_DIR / "hwc_overlap.md"


@dataclass(frozen=True)
class HwcMatchResult:
    frame: pd.DataFrame
    normalized_path: Path
    report_path: Path


def normalize_planet_name(name: object) -> str:
    if pd.isna(name):
        return ""
    text = str(name).strip().lower()
    text = re.sub(r"[-_]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def load_phl_hwc_benchmark(path: Path = DEFAULT_PHL_PATH) -> pd.DataFrame:
    frame = pd.read_csv(path)
    required = ["P_NAME", "P_HABITABLE", "P_HABZONE_CON", "P_HABZONE_OPT", "P_ESI"]
    missing = [column for column in required if column not in frame.columns]
    if missing:
        raise ValueError(f"PHL/HWC benchmark is missing required column(s): {', '.join(missing)}")
    benchmark = frame.loc[frame["P_HABITABLE"].fillna(0).astype(int) > 0, required].copy()
    benchmark["normalized_pl_name"] = benchmark["P_NAME"].map(normalize_planet_name)
    benchmark["hwc_conservative_match"] = (benchmark["P_HABITABLE"].astype(int) == 1) | (
        benchmark["P_HABZONE_CON"].fillna(0).astype(int) == 1
    )
    benchmark["hwc_optimistic_match"] = benchmark["P_HABITABLE"].astype(int).isin([1, 2]) | (
        benchmark["P_HABZONE_OPT"].fillna(0).astype(int) == 1
    )
    benchmark = benchmark.rename(columns={"P_ESI": "phl_esi"})
    return benchmark[
        [
            "P_NAME",
            "normalized_pl_name",
            "phl_esi",
            "hwc_conservative_match",
            "hwc_optimistic_match",
        ]
    ]


def attach_hwc_flags(
    nea_frame: pd.DataFrame, hwc_frame: pd.DataFrame | None = None
) -> pd.DataFrame:
    benchmark = load_phl_hwc_benchmark() if hwc_frame is None else hwc_frame.copy()
    if "normalized_pl_name" not in benchmark.columns:
        benchmark["normalized_pl_name"] = benchmark["P_NAME"].map(normalize_planet_name)
    if "hwc_conservative_match" not in benchmark.columns:
        benchmark["hwc_conservative_match"] = benchmark["P_HABITABLE"].fillna(0).astype(int) == 1
    if "hwc_optimistic_match" not in benchmark.columns:
        benchmark["hwc_optimistic_match"] = benchmark["P_HABITABLE"].fillna(0).astype(int) > 0

    output = nea_frame.copy()
    output["normalized_pl_name"] = output["pl_name"].map(normalize_planet_name)
    columns = [
        "normalized_pl_name",
        "hwc_conservative_match",
        "hwc_optimistic_match",
    ]
    if "phl_esi" in benchmark.columns:
        columns.append("phl_esi")
    matched = output.merge(benchmark[columns], on="normalized_pl_name", how="left")
    matched["hwc_conservative_match"] = matched["hwc_conservative_match"].fillna(False).astype(bool)
    matched["hwc_optimistic_match"] = matched["hwc_optimistic_match"].fillna(False).astype(bool)
    return matched


def build_hwc_overlap(
    nea_frame: pd.DataFrame,
    normalized_path: Path = DEFAULT_HWC_NORMALIZED_PATH,
    report_path: Path = DEFAULT_HWC_OVERLAP_REPORT,
) -> HwcMatchResult:
    benchmark = load_phl_hwc_benchmark()
    matched = attach_hwc_flags(nea_frame, benchmark)
    ensure_parent(normalized_path)
    benchmark.to_parquet(normalized_path, index=False)

    matched_count = int(matched["hwc_optimistic_match"].sum())
    report = f"""# HWC/PHL Benchmark Overlap

This project uses the bundled PHL Exoplanet Catalog 2019 habitability fields as
a reproducible local proxy for HWC-style conservative and optimistic benchmark
flags. The flags are weak labels for comparison only, not ground truth.

- PHL benchmark candidates: {len(benchmark)}
- NEA rows checked: {len(nea_frame)}
- NEA rows matched to optimistic benchmark: {matched_count}
- Matching key: normalized planet name

Unmatched benchmark planets should be reviewed before scientific claims because
catalog naming, archive vintage, and composite-parameter updates can differ.
"""
    write_text(report_path, report)
    return HwcMatchResult(frame=matched, normalized_path=normalized_path, report_path=report_path)
