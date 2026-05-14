import pandas as pd

from astrobio_targets.ml.datasets import build_ml_dataset


def test_build_ml_dataset_excludes_label_and_hwc_flags_from_features():
    frame = pd.DataFrame(
        {
            "pl_name": ["a", "b"],
            "hostname": ["A", "B"],
            "hwc_optimistic_match": [True, False],
            "hwc_conservative_match": [False, False],
            "physical_interest_score": [0.8, 0.2],
            "observability_score": [0.7, 0.1],
            "data_quality_score": [0.9, 0.5],
            "final_priority_score": [0.8, 0.2],
        }
    )

    dataset = build_ml_dataset(frame)

    assert "hwc_optimistic_match" not in dataset.feature_names
    assert "hwc_conservative_match" not in dataset.feature_names
    assert dataset.labels.tolist() == [1, 0]
