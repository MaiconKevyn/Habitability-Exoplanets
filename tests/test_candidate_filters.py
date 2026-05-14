import pandas as pd

from astrobio_targets.features.habitability import build_candidate_funnel
from astrobio_targets.features.stellar import is_mk_star


def test_is_mk_star_uses_spectral_type_then_temperature_fallback():
    assert is_mk_star("M8 V", None)
    assert is_mk_star("K2 V", None)
    assert is_mk_star(None, 3500)
    assert not is_mk_star("G2 V", 5772)


def test_build_candidate_funnel_separates_conservative_broad_and_exploratory_samples():
    frame = pd.DataFrame(
        {
            "pl_name": ["temperate m", "hot m", "temperate g", "cool k"],
            "st_spectype": ["M3 V", "M3 V", "G2 V", "K5 V"],
            "st_teff_k": [3400, 3400, 5772, 4200],
            "incident_flux_searth": [1.0, 10.0, 1.0, 0.3],
            "equilibrium_temperature_derived_k": [255.0, 480.0, 255.0, 200.0],
        }
    )

    result = build_candidate_funnel(frame)

    assert result.counts["input"] == 4
    assert result.counts["mk_stars"] == 3
    assert result.counts["conservative"] == 1
    assert result.counts["broad"] == 2
    assert set(result.broad["pl_name"]) == {"temperate m", "cool k"}
