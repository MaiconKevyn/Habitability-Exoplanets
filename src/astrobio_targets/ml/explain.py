from __future__ import annotations

from pathlib import Path

import pandas as pd

from astrobio_targets.constants import MODELS_DIR, PROCESSED_DATA_DIR, REPORTS_DIR
from astrobio_targets.io import markdown_table, write_text


def write_explainability_report(
    ranked_path: Path = PROCESSED_DATA_DIR / "ranked_targets_v0.1.parquet",
    importance_path: Path = MODELS_DIR / "feature_importance_v0.1.csv",
    report_path: Path = REPORTS_DIR / "explainability.md",
    audit_path: Path = REPORTS_DIR / "audit_notes.md",
) -> None:
    ranked = pd.read_parquet(ranked_path)
    importance = pd.read_csv(importance_path) if importance_path.exists() else pd.DataFrame()
    top_importance = (
        importance.groupby("feature")["importance"].mean().sort_values(ascending=False).head(10)
        if not importance.empty
        else pd.Series(dtype=float)
    )
    local_columns = ["rank", "pl_name", "why_ranked_high", "why_ranked_low_or_uncertain"]
    local_explanations = markdown_table(ranked[local_columns].head(20))
    write_text(
        report_path,
        f"""# Explainability

Feature importance is computed from classical baselines. The interpretation is
comparative and descriptive; it does not establish causal habitability.

## Dominant Features

{markdown_table(top_importance.reset_index(name="mean_importance"))}

## Top Local Explanations

{local_explanations}
""",
    )
    missing_flags = [column for column in ranked.columns if column.startswith("missing_")]
    audit = (
        ranked[missing_flags].mean().sort_values(ascending=False)
        if missing_flags
        else pd.Series(dtype=float)
    )
    write_text(
        audit_path,
        f"""# Audit Notes

The ranking preserves missing-data flags and composite-source caveats instead of
hiding them behind the final score.

## Missingness Flags

{markdown_table(audit.reset_index(name="fraction").rename(columns={"index": "flag"}))}
""",
    )
