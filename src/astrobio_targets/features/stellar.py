from __future__ import annotations

import re
from typing import Any

import pandas as pd


def spectral_class(spectral_type: Any) -> str | None:
    if pd.isna(spectral_type):
        return None
    match = re.search(r"[OBAFGKM]", str(spectral_type).upper())
    return match.group(0) if match else None


def is_mk_star(spectral_type: Any, teff_k: Any) -> bool:
    star_class = spectral_class(spectral_type)
    if star_class in {"M", "K"}:
        return True
    if star_class is not None:
        return False
    try:
        teff = float(teff_k)
    except (TypeError, ValueError):
        return False
    return 2400 <= teff < 5300


def add_stellar_flags(frame: pd.DataFrame) -> pd.DataFrame:
    output = frame.copy()
    output["stellar_class"] = output["st_spectype"].map(spectral_class)
    output["stellar_class_mk_flag"] = [
        is_mk_star(spectral_type, teff)
        for spectral_type, teff in zip(
            output.get("st_spectype", []), output.get("st_teff_k", []), strict=False
        )
    ]
    return output
