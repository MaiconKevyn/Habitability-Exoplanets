from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

EARTH_EQUILIBRIUM_TEMP_K = 278.5


def incident_flux_from_luminosity(luminosity_lsun: Any, semi_major_axis_au: Any) -> float | None:
    try:
        luminosity = float(luminosity_lsun)
        semi_major_axis = float(semi_major_axis_au)
    except (TypeError, ValueError):
        return None
    if not np.isfinite(luminosity) or not np.isfinite(semi_major_axis) or semi_major_axis <= 0:
        return None
    return luminosity / semi_major_axis**2


def semi_major_axis_from_period(period_day: Any, stellar_mass_msun: Any) -> float | None:
    try:
        period_year = float(period_day) / 365.25
        stellar_mass = float(stellar_mass_msun)
    except (TypeError, ValueError):
        return None
    if period_year <= 0 or stellar_mass <= 0:
        return None
    return (stellar_mass * period_year**2) ** (1 / 3)


def equilibrium_temperature_k(incident_flux_searth: Any, bond_albedo: float = 0.3) -> float | None:
    try:
        flux = float(incident_flux_searth)
    except (TypeError, ValueError):
        return None
    if not np.isfinite(flux) or flux < 0:
        return None
    return EARTH_EQUILIBRIUM_TEMP_K * flux**0.25 * (1 - bond_albedo) ** 0.25


def add_physical_metrics(frame: pd.DataFrame, bond_albedo: float = 0.3) -> pd.DataFrame:
    output = frame.copy()
    if "pl_orbsmax_au" not in output.columns:
        output["pl_orbsmax_au"] = np.nan

    estimated_axis = [
        semi_major_axis_from_period(period, mass)
        for period, mass in zip(
            output.get("pl_orbper_day", pd.Series(np.nan, index=output.index)),
            output.get("st_mass_msun", pd.Series(np.nan, index=output.index)),
            strict=False,
        )
    ]
    output["pl_orbsmax_au_filled"] = output["pl_orbsmax_au"].fillna(
        pd.Series(estimated_axis, index=output.index)
    )
    output["pl_orbsmax_derived_flag"] = (
        output["pl_orbsmax_au"].isna() & output["pl_orbsmax_au_filled"].notna()
    )

    derived_flux = [
        incident_flux_from_luminosity(luminosity, axis)
        for luminosity, axis in zip(
            output.get("st_lum_lsun", pd.Series(np.nan, index=output.index)),
            output["pl_orbsmax_au_filled"],
            strict=False,
        )
    ]
    output["incident_flux_derived"] = output.get(
        "pl_insol_searth", pd.Series(np.nan, index=output.index)
    )
    output["incident_flux_derived"] = output["incident_flux_derived"].fillna(
        pd.Series(derived_flux, index=output.index)
    )
    output["incident_flux_source"] = np.where(
        output.get("pl_insol_searth", pd.Series(np.nan, index=output.index)).notna(),
        "catalog",
        "derived_luminosity_axis",
    )

    derived_teq = [
        equilibrium_temperature_k(flux, bond_albedo) for flux in output["incident_flux_derived"]
    ]
    output["equilibrium_temperature_derived_k"] = output.get(
        "pl_eqt_k", pd.Series(np.nan, index=output.index)
    ).fillna(pd.Series(derived_teq, index=output.index))
    output["equilibrium_temperature_source"] = np.where(
        output.get("pl_eqt_k", pd.Series(np.nan, index=output.index)).notna(),
        "catalog",
        "derived_flux_albedo",
    )

    mass = pd.to_numeric(output.get("pl_bmasse_mearth", np.nan), errors="coerce")
    radius = pd.to_numeric(output.get("pl_rade_rearth", np.nan), errors="coerce")
    output["density_earth"] = mass / radius**3
    output["surface_gravity_earth"] = mass / radius**2
    output["escape_velocity_earth"] = np.sqrt(mass / radius)
    output["density_derived"] = output["density_earth"] * 5.514
    output["surface_gravity_m_s2"] = output["surface_gravity_earth"] * 9.80665
    output["escape_velocity_km_s"] = output["escape_velocity_earth"] * 11.186
    output.replace([np.inf, -np.inf], np.nan, inplace=True)
    return output
