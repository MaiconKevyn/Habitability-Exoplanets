from __future__ import annotations

import pandas as pd


def precision_at_k(frame: pd.DataFrame, label_column: str, k: int = 20) -> float:
    top = frame.head(k)
    if top.empty or label_column not in top:
        return float("nan")
    return float(top[label_column].astype(bool).mean())


def top_k_overlap(frame: pd.DataFrame, label_column: str, k: int = 20) -> int:
    top = frame.head(k)
    if top.empty or label_column not in top:
        return 0
    return int(top[label_column].astype(bool).sum())
