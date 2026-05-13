import pandas as pd

from astrobio_targets.validation.quality_flags import add_quality_flags
from astrobio_targets.validation.units import normalize_nea_pscomppars


def test_normalize_nea_pscomppars_standardizes_units_and_preserves_uncertainty_columns():
    raw = pd.DataFrame(
        {
            "pl_name": ["Earth analog"],
            "hostname": ["Sun"],
            "discoverymethod": ["Transit"],
            "disc_year": [2026],
            "pl_orbper": [365.25],
            "pl_orbpererr1": [0.1],
            "pl_orbpererr2": [-0.2],
            "pl_orbsmax": [1.0],
            "pl_orbsmaxerr1": [0.01],
            "pl_orbsmaxerr2": [-0.02],
            "pl_rade": [1.0],
            "pl_radeerr1": [0.1],
            "pl_radeerr2": [-0.2],
            "pl_bmasse": [1.0],
            "pl_bmasseerr1": [0.3],
            "pl_bmasseerr2": [-0.4],
            "pl_orbeccen": [0.0167],
            "pl_insol": [1.0],
            "pl_eqt": [255.0],
            "st_spectype": ["G2 V"],
            "st_teff": [5772.0],
            "st_rad": [1.0],
            "st_mass": [1.0],
            "st_lum": [0.0],
            "ra": [0.0],
            "dec": [0.0],
            "sy_dist": [1.0],
            "sy_vmag": [4.8],
            "sy_jmag": [3.6],
            "sy_kmag": [3.3],
        }
    )

    normalized = normalize_nea_pscomppars(raw)

    assert normalized.loc[0, "pl_orbper_day"] == 365.25
    assert normalized.loc[0, "pl_rade_rearth_err_plus"] == 0.1
    assert normalized.loc[0, "pl_rade_rearth_err_minus"] == 0.2
    assert normalized.loc[0, "st_lum_lsun"] == 1.0


def test_add_quality_flags_marks_missing_essential_fields():
    frame = pd.DataFrame(
        {
            "pl_bmasse_mearth": [None],
            "pl_rade_rearth": [1.2],
            "st_rad_rsun": [None],
            "sy_jmag": [None],
            "pl_orbeccen": [0.6],
            "source_table": ["pscomppars"],
        }
    )

    flagged = add_quality_flags(frame)

    assert flagged.loc[0, "missing_mass_flag"]
    assert flagged.loc[0, "missing_stellar_radius_flag"]
    assert flagged.loc[0, "missing_jmag_flag"]
    assert flagged.loc[0, "high_eccentricity_flag"]
    assert flagged.loc[0, "multi_reference_composite_flag"]
