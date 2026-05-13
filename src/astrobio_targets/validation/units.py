from __future__ import annotations

import numpy as np
import pandas as pd

NUMERIC_COLUMNS = [
    "disc_year",
    "pl_orbper",
    "pl_orbpererr1",
    "pl_orbpererr2",
    "pl_orbsmax",
    "pl_orbsmaxerr1",
    "pl_orbsmaxerr2",
    "pl_rade",
    "pl_radeerr1",
    "pl_radeerr2",
    "pl_bmasse",
    "pl_bmasseerr1",
    "pl_bmasseerr2",
    "pl_orbeccen",
    "pl_orbeccenerr1",
    "pl_orbeccenerr2",
    "pl_insol",
    "pl_insolerr1",
    "pl_insolerr2",
    "pl_eqt",
    "pl_eqterr1",
    "pl_eqterr2",
    "st_teff",
    "st_tefferr1",
    "st_tefferr2",
    "st_rad",
    "st_raderr1",
    "st_raderr2",
    "st_mass",
    "st_masserr1",
    "st_masserr2",
    "st_lum",
    "ra",
    "dec",
    "sy_dist",
    "sy_disterr1",
    "sy_disterr2",
    "sy_vmag",
    "sy_jmag",
    "sy_kmag",
]


def _numeric(frame: pd.DataFrame, column: str) -> pd.Series:
    if column not in frame.columns:
        return pd.Series(np.nan, index=frame.index, dtype="float64")
    return pd.to_numeric(frame[column], errors="coerce")


def _text(frame: pd.DataFrame, column: str) -> pd.Series:
    if column not in frame.columns:
        return pd.Series("", index=frame.index, dtype="object")
    return frame[column].fillna("").astype(str)


def _err_plus(frame: pd.DataFrame, column: str) -> pd.Series:
    return _numeric(frame, column).abs()


def _err_minus(frame: pd.DataFrame, column: str) -> pd.Series:
    return _numeric(frame, column).abs()


def normalize_nea_pscomppars(frame: pd.DataFrame) -> pd.DataFrame:
    output = pd.DataFrame(index=frame.index)
    output["pl_name"] = _text(frame, "pl_name")
    output["hostname"] = _text(frame, "hostname")
    output["source_catalog"] = "NASA Exoplanet Archive"
    output["source_table"] = "pscomppars"
    output["source_reference"] = _text(frame, "disc_refname")
    output["gaia_source_id"] = _text(frame, "gaia_dr3_id").where(
        _text(frame, "gaia_dr3_id") != "", _text(frame, "gaia_dr2_id")
    )
    output["tic_id"] = _text(frame, "tic_id")
    output["ra"] = _numeric(frame, "ra")
    output["dec"] = _numeric(frame, "dec")
    output["sy_dist_pc"] = _numeric(frame, "sy_dist")
    output["sy_dist_pc_err_plus"] = _err_plus(frame, "sy_disterr1")
    output["sy_dist_pc_err_minus"] = _err_minus(frame, "sy_disterr2")

    output["pl_orbper_day"] = _numeric(frame, "pl_orbper")
    output["pl_orbper_day_err_plus"] = _err_plus(frame, "pl_orbpererr1")
    output["pl_orbper_day_err_minus"] = _err_minus(frame, "pl_orbpererr2")
    output["pl_orbsmax_au"] = _numeric(frame, "pl_orbsmax")
    output["pl_orbsmax_au_err_plus"] = _err_plus(frame, "pl_orbsmaxerr1")
    output["pl_orbsmax_au_err_minus"] = _err_minus(frame, "pl_orbsmaxerr2")
    output["pl_rade_rearth"] = _numeric(frame, "pl_rade")
    output["pl_rade_rearth_err_plus"] = _err_plus(frame, "pl_radeerr1")
    output["pl_rade_rearth_err_minus"] = _err_minus(frame, "pl_radeerr2")
    output["pl_bmasse_mearth"] = _numeric(frame, "pl_bmasse")
    output["pl_bmasse_mearth_err_plus"] = _err_plus(frame, "pl_bmasseerr1")
    output["pl_bmasse_mearth_err_minus"] = _err_minus(frame, "pl_bmasseerr2")
    output["pl_bmassprov"] = _text(frame, "pl_bmassprov")
    output["pl_orbeccen"] = _numeric(frame, "pl_orbeccen")
    output["pl_orbeccen_err_plus"] = _err_plus(frame, "pl_orbeccenerr1")
    output["pl_orbeccen_err_minus"] = _err_minus(frame, "pl_orbeccenerr2")
    output["pl_insol_searth"] = _numeric(frame, "pl_insol")
    output["pl_insol_searth_err_plus"] = _err_plus(frame, "pl_insolerr1")
    output["pl_insol_searth_err_minus"] = _err_minus(frame, "pl_insolerr2")
    output["pl_eqt_k"] = _numeric(frame, "pl_eqt")
    output["pl_eqt_k_err_plus"] = _err_plus(frame, "pl_eqterr1")
    output["pl_eqt_k_err_minus"] = _err_minus(frame, "pl_eqterr2")
    output["discoverymethod"] = _text(frame, "discoverymethod")
    output["disc_year"] = _numeric(frame, "disc_year")

    output["st_spectype"] = _text(frame, "st_spectype")
    output["st_teff_k"] = _numeric(frame, "st_teff")
    output["st_teff_k_err_plus"] = _err_plus(frame, "st_tefferr1")
    output["st_teff_k_err_minus"] = _err_minus(frame, "st_tefferr2")
    output["st_rad_rsun"] = _numeric(frame, "st_rad")
    output["st_rad_rsun_err_plus"] = _err_plus(frame, "st_raderr1")
    output["st_rad_rsun_err_minus"] = _err_minus(frame, "st_raderr2")
    output["st_mass_msun"] = _numeric(frame, "st_mass")
    output["st_mass_msun_err_plus"] = _err_plus(frame, "st_masserr1")
    output["st_mass_msun_err_minus"] = _err_minus(frame, "st_masserr2")
    output["st_lum_log_lsun"] = _numeric(frame, "st_lum")
    output["st_lum_lsun"] = np.power(10.0, output["st_lum_log_lsun"])
    output.loc[output["st_lum_log_lsun"].isna(), "st_lum_lsun"] = np.nan
    output["st_met_dex"] = _numeric(frame, "st_met")
    output["st_logg"] = _numeric(frame, "st_logg")
    output["sy_vmag"] = _numeric(frame, "sy_vmag")
    output["sy_jmag"] = _numeric(frame, "sy_jmag")
    output["sy_kmag"] = _numeric(frame, "sy_kmag")
    return output
