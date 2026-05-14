import pandas as pd

from astrobio_targets.data.hwc import attach_hwc_flags, normalize_planet_name


def test_normalize_planet_name_handles_case_spacing_and_hyphen_variants():
    assert normalize_planet_name("  TRAPPIST 1 e ") == normalize_planet_name("trappist-1 e")


def test_attach_hwc_flags_matches_phl_benchmark_to_nea_names():
    nea = pd.DataFrame(
        {"pl_name": ["GJ 273 b", "Kepler-999 x"], "hostname": ["GJ 273", "Kepler-999"]}
    )
    phl = pd.DataFrame(
        {
            "P_NAME": ["gj-273 b"],
            "P_HABITABLE": [1],
            "P_HABZONE_CON": [0],
            "P_HABZONE_OPT": [1],
            "P_ESI": [0.84],
        }
    )

    matched = attach_hwc_flags(nea, phl)

    assert matched.loc[0, "hwc_conservative_match"]
    assert matched.loc[0, "hwc_optimistic_match"]
    assert not matched.loc[1, "hwc_optimistic_match"]
