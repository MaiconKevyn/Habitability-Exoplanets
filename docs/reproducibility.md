# Reproducibility

Run `make setup` followed by `make reproduce`. The pipeline uses cached raw
NASA data when available, saved ADQL queries, generated manifests, versioned
processed datasets, and deterministic random seeds for uncertainty and ML steps.
