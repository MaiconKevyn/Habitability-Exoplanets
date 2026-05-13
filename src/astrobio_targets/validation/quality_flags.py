from __future__ import annotations

import numpy as np
import pandas as pd

ESSENTIAL_COLUMNS = [
    "pl_rade_rearth",
    "pl_bmasse_mearth",
    "pl_orbsmax_au",
    "pl_insol_searth",
    "pl_eqt_k",
    "st_teff_k",
    "st_rad_rsun",
    "st_mass_msun",
    "sy_dist_pc",
    "sy_jmag",
]


def add_quality_flags(frame: pd.DataFrame) -> pd.DataFrame:
    output = frame.copy()
    output["missing_mass_flag"] = output.get(
        "pl_bmasse_mearth", pd.Series(np.nan, index=output.index)
    ).isna()
    output["missing_radius_flag"] = output.get(
        "pl_rade_rearth", pd.Series(np.nan, index=output.index)
    ).isna()
    mass_provider = (
        output.get("pl_bmassprov", pd.Series("", index=output.index)).astype(str).str.lower()
    )
    output["calculated_mass_flag"] = ~mass_provider.str.contains("mass", na=False)
    output["calculated_radius_flag"] = False
    output["missing_stellar_radius_flag"] = output.get(
        "st_rad_rsun", pd.Series(np.nan, index=output.index)
    ).isna()
    output["missing_jmag_flag"] = output.get(
        "sy_jmag", pd.Series(np.nan, index=output.index)
    ).isna()
    output["high_eccentricity_flag"] = (
        pd.to_numeric(
            output.get("pl_orbeccen", pd.Series(np.nan, index=output.index)), errors="coerce"
        )
        > 0.4
    )
    output["multi_reference_composite_flag"] = (
        output.get("source_table", pd.Series("", index=output.index)).astype(str).str.lower()
        == "pscomppars"
    )

    present = pd.DataFrame(index=output.index)
    for column in ESSENTIAL_COLUMNS:
        present[column] = output[column].notna() if column in output.columns else False
    output["essential_completeness_fraction"] = present.mean(axis=1)

    err_columns = [column for column in output.columns if column.endswith("_err_plus")]
    if err_columns:
        output["uncertainty_coverage_fraction"] = output[err_columns].notna().mean(axis=1)
    else:
        output["uncertainty_coverage_fraction"] = 0.0

    output["low_provenance_confidence_flag"] = (
        output["essential_completeness_fraction"] < 0.5
    ) | output["multi_reference_composite_flag"]
    output["data_quality_score"] = (
        0.75 * output["essential_completeness_fraction"]
        + 0.25 * output["uncertainty_coverage_fraction"]
    ).clip(0, 1)
    output["measurement_uncertainty_fraction"] = _estimate_uncertainty_fraction(output)
    return output


def missingness_by_group(
    frame: pd.DataFrame, group_column: str, columns: list[str]
) -> pd.DataFrame:
    rows = []
    for group_value, group in frame.groupby(group_column, dropna=False):
        row = {group_column: group_value, "row_count": len(group)}
        for column in columns:
            row[f"{column}_missing_fraction"] = (
                float(group[column].isna().mean()) if column in group else 1.0
            )
        rows.append(row)
    return pd.DataFrame(rows)


def _estimate_uncertainty_fraction(frame: pd.DataFrame) -> pd.Series:
    components: list[pd.Series] = []
    pairs = [
        ("pl_rade_rearth", "pl_rade_rearth_err_plus", "pl_rade_rearth_err_minus"),
        ("pl_bmasse_mearth", "pl_bmasse_mearth_err_plus", "pl_bmasse_mearth_err_minus"),
        ("pl_orbsmax_au", "pl_orbsmax_au_err_plus", "pl_orbsmax_au_err_minus"),
        ("pl_insol_searth", "pl_insol_searth_err_plus", "pl_insol_searth_err_minus"),
        ("pl_eqt_k", "pl_eqt_k_err_plus", "pl_eqt_k_err_minus"),
        ("st_teff_k", "st_teff_k_err_plus", "st_teff_k_err_minus"),
        ("st_rad_rsun", "st_rad_rsun_err_plus", "st_rad_rsun_err_minus"),
        ("st_mass_msun", "st_mass_msun_err_plus", "st_mass_msun_err_minus"),
    ]
    for value_col, plus_col, minus_col in pairs:
        if not {value_col, plus_col, minus_col}.issubset(frame.columns):
            continue
        value = pd.to_numeric(frame[value_col], errors="coerce").abs()
        err = (
            pd.to_numeric(frame[plus_col], errors="coerce").abs()
            + pd.to_numeric(frame[minus_col], errors="coerce").abs()
        ) / 2
        ratio = (err / value.replace(0, np.nan)).replace([np.inf, -np.inf], np.nan)
        components.append(ratio.clip(0, 2))
    if not components:
        return pd.Series(0.5, index=frame.index)
    stacked = pd.concat(components, axis=1)
    return stacked.mean(axis=1).fillna(0.5).clip(0.02, 1.5)
