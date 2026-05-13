import math

import pandas as pd

from astrobio_targets.features.observability import calculate_tsm
from astrobio_targets.features.planetary import add_physical_metrics, equilibrium_temperature_k


def test_earth_sun_physical_metrics_match_reference_values():
    frame = pd.DataFrame(
        {
            "pl_name": ["Earth analog"],
            "pl_bmasse_mearth": [1.0],
            "pl_rade_rearth": [1.0],
            "pl_orbsmax_au": [1.0],
            "st_lum_lsun": [1.0],
            "st_teff_k": [5772.0],
            "st_rad_rsun": [1.0],
            "sy_jmag": [3.6],
        }
    )

    metrics = add_physical_metrics(frame)

    assert math.isclose(metrics.loc[0, "incident_flux_derived"], 1.0, rel_tol=1e-6)
    assert 250 <= metrics.loc[0, "equilibrium_temperature_derived_k"] <= 260
    assert math.isclose(metrics.loc[0, "surface_gravity_earth"], 1.0, rel_tol=1e-6)
    assert math.isclose(metrics.loc[0, "escape_velocity_earth"], 1.0, rel_tol=1e-6)
    assert math.isclose(metrics.loc[0, "density_earth"], 1.0, rel_tol=1e-6)


def test_equilibrium_temperature_uses_albedo_and_incident_flux():
    assert 250 <= equilibrium_temperature_k(1.0, bond_albedo=0.3) <= 260


def test_tsm_is_null_when_required_inputs_are_missing():
    assert (
        calculate_tsm(
            radius_rearth=1.5, mass_mearth=None, teq_k=300, stellar_radius_rsun=0.3, jmag=9
        )
        is None
    )
    assert (
        calculate_tsm(radius_rearth=1.5, mass_mearth=5, teq_k=300, stellar_radius_rsun=None, jmag=9)
        is None
    )
