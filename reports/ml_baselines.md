# ML Baselines

The models are weak-label baselines for comparison with the heuristic ranking.
They do not infer true habitability or life detection.

## Metrics

| model | roc_auc | pr_auc | f1 | balanced_accuracy |
| --- | --- | --- | --- | --- |
| logistic_regression | 0.8376436781609194 | 0.5264286276541179 | 0.46808510638297873 | 0.7514367816091954 |
| random_forest | 0.8994252873563218 | 0.7252081742619045 | 0.5106382978723404 | 0.8017241379310345 |
| gradient_boosting | 0.9195402298850573 | 0.7565120065120067 | 0.5106382978723404 | 0.8017241379310345 |

## Mean Feature Importance

| feature | mean_importance |
| --- | --- |
| incident_flux_derived | 0.9661894681384372 |
| physical_interest_score | 0.6896495166345419 |
| pl_rade_rearth | 0.6698464415433504 |
| sy_dist_pc | 0.17424695504045215 |
| observability_score | 0.13509455768163883 |
| data_quality_score | 0.11945023566059836 |
| tsm | 0.061469179304858214 |
| pl_bmasse_mearth | 0.05629351618355253 |
| uncertainty_penalty | 0.04405533581582014 |

## Leakage Guardrail

HWC benchmark flags are used only as labels and are excluded from model features.
