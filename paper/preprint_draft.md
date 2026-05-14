# Uncertainty-Aware Prioritization of Potentially Temperate M/K-Star Exoplanets

## Abstract

We present a reproducible Python framework for prioritizing potentially
temperate exoplanets around M/K stars for astrobiological and atmospheric
follow-up. The framework combines public catalog data, physical screening,
observability proxies, data-quality flags, uncertainty intervals, weak external
benchmarks, and classical ML baselines. It does not claim habitability or life
detection.

## 1. Introduction

Target prioritization is a practical bottleneck in exoplanet follow-up. Public
catalogs provide useful but incomplete and heterogeneous measurements.

## 2. Data Sources

The MVP uses NASA Exoplanet Archive `pscomppars` and the bundled PHL Exoplanet
Catalog 2019 as a weak benchmark source.

## 3. Candidate Selection

Candidates are screened for M/K host stars and potentially temperate flux or
equilibrium-temperature ranges.

## 4. Physical and Observational Metrics

The pipeline computes incident flux, equilibrium temperature, density, surface
gravity, escape velocity, TSM/ESM proxies, and data quality metrics.

## 5. Uncertainty Propagation

Score intervals are generated with deterministic Monte Carlo sampling around
measurement-uncertainty proxies.

## 6. Ranking Framework

The final score is an auditable weighted combination of physical interest,
observability, data quality, and uncertainty.

## 7. Machine Learning Baselines

Logistic regression, random forest, and gradient boosting are used only as
comparative weak-label baselines.

## 8. Results

Generated tables in `reports/` list ranked targets, top-20 cards, model metrics,
feature importance, and uncertainty summaries.

## 9. Discussion

The ranking is designed for transparency and follow-up triage, not truth claims.

## 10. Limitations

Composite catalog values, missing measurements, weak labels, and configurable
weights limit interpretation.

## 11. Reproducibility and Data Availability

Run `make reproduce` to regenerate datasets, reports, figures, and the draft.

## 12. Conclusion

The framework makes astrobiological target prioritization more transparent,
auditable, and extensible.
