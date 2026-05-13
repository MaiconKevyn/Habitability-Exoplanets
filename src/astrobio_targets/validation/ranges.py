from __future__ import annotations

import pandas as pd

PLAUSIBLE_RANGES = {
    "pl_rade_rearth": (0.1, 100.0),
    "pl_bmasse_mearth": (0.001, 10000.0),
    "pl_orbsmax_au": (0.001, 1000.0),
    "pl_insol_searth": (0.0, 100000.0),
    "pl_eqt_k": (1.0, 5000.0),
    "st_teff_k": (1000.0, 50000.0),
    "st_rad_rsun": (0.01, 1000.0),
    "st_mass_msun": (0.01, 100.0),
    "sy_dist_pc": (0.0, 100000.0),
}


def range_issue_summary(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for column, (minimum, maximum) in PLAUSIBLE_RANGES.items():
        if column not in frame.columns:
            continue
        values = pd.to_numeric(frame[column], errors="coerce")
        rows.append(
            {
                "column": column,
                "missing_count": int(values.isna().sum()),
                "below_min_count": int((values < minimum).sum()),
                "above_max_count": int((values > maximum).sum()),
                "minimum": minimum,
                "maximum": maximum,
            }
        )
    return pd.DataFrame(rows)
