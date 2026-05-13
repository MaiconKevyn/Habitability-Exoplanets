from __future__ import annotations

import numpy as np
import pandas as pd


def add_score_uncertainty(
    frame: pd.DataFrame, samples: int = 1000, seed: int = 12345
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    output = frame.copy()
    scores = pd.to_numeric(output["final_priority_score"], errors="coerce").fillna(0).clip(0, 1)
    uncertainty = pd.to_numeric(
        output.get("measurement_uncertainty_fraction", pd.Series(0.25, index=output.index)),
        errors="coerce",
    ).fillna(0.25)
    std = (0.03 + 0.20 * uncertainty.clip(0, 1.5)).to_numpy()
    draws = rng.normal(
        loc=scores.to_numpy()[:, None], scale=std[:, None], size=(len(output), samples)
    )
    draws = np.clip(draws, 0, 1)
    output["final_priority_score_p05"] = np.percentile(draws, 5, axis=1)
    output["final_priority_score_p16"] = np.percentile(draws, 16, axis=1)
    output["final_priority_score_p50"] = np.percentile(draws, 50, axis=1)
    output["final_priority_score_p84"] = np.percentile(draws, 84, axis=1)
    output["final_priority_score_p95"] = np.percentile(draws, 95, axis=1)
    output["uncertainty_score_width"] = (
        output["final_priority_score_p95"] - output["final_priority_score_p05"]
    )
    return output
