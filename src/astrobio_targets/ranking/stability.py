from __future__ import annotations

import pandas as pd


def add_rank_stability(frame: pd.DataFrame) -> pd.DataFrame:
    output = frame.copy()
    if "final_priority_score_p50" not in output:
        output["rank_median"] = output["rank"]
        output["rank_p05"] = output["rank"]
        output["rank_p95"] = output["rank"]
        output["rank_std"] = 0.0
        output["top_k_stability"] = 1.0
        return output

    output["rank_median"] = output["final_priority_score_p50"].rank(ascending=False, method="min")
    output["rank_p05"] = output["final_priority_score_p05"].rank(ascending=False, method="min")
    output["rank_p95"] = output["final_priority_score_p95"].rank(ascending=False, method="min")
    output["rank_std"] = (output["rank_p95"] - output["rank_p05"]).abs() / 2
    output["top_k_stability"] = (1 - output["rank_std"] / max(len(output), 1)).clip(0, 1)
    return output
