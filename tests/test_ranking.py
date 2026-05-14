import pandas as pd

from astrobio_targets.ranking.scoring import rank_targets


def test_rank_targets_outputs_score_decomposition_and_local_reasons():
    frame = pd.DataFrame(
        {
            "pl_name": ["strong", "weak"],
            "hostname": ["A", "B"],
            "incident_flux_derived": [1.0, 8.0],
            "pl_rade_rearth": [1.2, 12.0],
            "pl_bmasse_mearth": [2.0, 300.0],
            "tsm": [50.0, 2.0],
            "sy_dist_pc": [10.0, 400.0],
            "data_quality_score": [0.9, 0.2],
            "measurement_uncertainty_fraction": [0.1, 0.8],
        }
    )

    ranked = rank_targets(frame)

    assert ranked.loc[0, "rank"] == 1
    assert ranked.loc[0, "pl_name"] == "strong"
    assert ranked.loc[0, "physical_interest_score"] > ranked.loc[1, "physical_interest_score"]
    assert ranked.loc[0, "why_ranked_high"]
    assert "data" in ranked.loc[1, "data_caveats"].lower()
