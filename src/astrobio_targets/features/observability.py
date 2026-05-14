from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def calculate_tsm(
    radius_rearth: Any,
    mass_mearth: Any,
    teq_k: Any,
    stellar_radius_rsun: Any,
    jmag: Any,
) -> float | None:
    try:
        radius = float(radius_rearth)
        mass = float(mass_mearth)
        teq = float(teq_k)
        stellar_radius = float(stellar_radius_rsun)
        j_magnitude = float(jmag)
    except (TypeError, ValueError):
        return None
    if min(radius, mass, teq, stellar_radius) <= 0 or not np.isfinite(j_magnitude):
        return None
    return float((radius**3 * teq) / (mass * stellar_radius**2) * 10 ** (-j_magnitude / 5))


def calculate_esm(
    teq_k: Any,
    stellar_teff_k: Any,
    radius_rearth: Any,
    stellar_radius_rsun: Any,
    kmag: Any,
) -> float | None:
    try:
        teq = float(teq_k)
        stellar_teff = float(stellar_teff_k)
        radius = float(radius_rearth)
        stellar_radius = float(stellar_radius_rsun)
        k_magnitude = float(kmag)
    except (TypeError, ValueError):
        return None
    if min(teq, stellar_teff, radius, stellar_radius) <= 0 or not np.isfinite(k_magnitude):
        return None
    contrast_proxy = (teq / stellar_teff) ** 4 * (radius / (109.1 * stellar_radius)) ** 2
    return float(contrast_proxy * 10 ** (-k_magnitude / 5) * 1e6)


def add_observability_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    output = frame.copy()
    output["tsm"] = [
        calculate_tsm(radius, mass, teq, stellar_radius, jmag)
        for radius, mass, teq, stellar_radius, jmag in zip(
            output.get("pl_rade_rearth", pd.Series(np.nan, index=output.index)),
            output.get("pl_bmasse_mearth", pd.Series(np.nan, index=output.index)),
            output.get("equilibrium_temperature_derived_k", pd.Series(np.nan, index=output.index)),
            output.get("st_rad_rsun", pd.Series(np.nan, index=output.index)),
            output.get("sy_jmag", pd.Series(np.nan, index=output.index)),
            strict=False,
        )
    ]
    output["esm"] = [
        calculate_esm(teq, st_teff, radius, stellar_radius, kmag)
        for teq, st_teff, radius, stellar_radius, kmag in zip(
            output.get("equilibrium_temperature_derived_k", pd.Series(np.nan, index=output.index)),
            output.get("st_teff_k", pd.Series(np.nan, index=output.index)),
            output.get("pl_rade_rearth", pd.Series(np.nan, index=output.index)),
            output.get("st_rad_rsun", pd.Series(np.nan, index=output.index)),
            output.get("sy_kmag", pd.Series(np.nan, index=output.index)),
            strict=False,
        )
    ]
    output["scale_height_proxy"] = output.get(
        "equilibrium_temperature_derived_k", pd.Series(np.nan, index=output.index)
    ) / output.get("surface_gravity_earth", pd.Series(np.nan, index=output.index))
    output.replace([np.inf, -np.inf], np.nan, inplace=True)
    return output
