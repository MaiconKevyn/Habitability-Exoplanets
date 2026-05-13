import pandas as pd

from astrobio_targets.features.uncertainty import add_score_uncertainty


def test_score_uncertainty_is_reproducible_with_fixed_seed():
    frame = pd.DataFrame(
        {
            "pl_name": ["a", "b"],
            "final_priority_score": [0.7, 0.4],
            "measurement_uncertainty_fraction": [0.1, 0.2],
        }
    )

    first = add_score_uncertainty(frame, samples=200, seed=7)
    second = add_score_uncertainty(frame, samples=200, seed=7)

    assert first["final_priority_score_p50"].tolist() == second["final_priority_score_p50"].tolist()


def test_score_interval_width_increases_with_uncertainty():
    frame = pd.DataFrame(
        {
            "pl_name": ["low", "high"],
            "final_priority_score": [0.5, 0.5],
            "measurement_uncertainty_fraction": [0.05, 0.5],
        }
    )

    result = add_score_uncertainty(frame, samples=300, seed=11)

    assert result.loc[1, "uncertainty_score_width"] > result.loc[0, "uncertainty_score_width"]
