# Research Direction

## Current Project Stage

The project is currently an exploratory analysis of catalog-level exoplanet habitability labels. The most defensible interpretation is descriptive: the code examines how `P_HABITABLE`, `P_ESI`, detection method, stellar type, and planetary parameters are distributed in the PHL Exoplanet Catalog 2019.

The repository should not yet be presented as a predictive habitability model. The current class labels are inherited from the catalog, and the oversampling step is useful for visualization only.

## Structural Priorities

1. Keep data loading, data validation, balancing, and visualization as separate responsibilities.
2. Treat every external catalog as a versioned data source with documented provenance.
3. Add tests around loaders and plotting functions before adding new analysis.
4. Prefer reproducible analysis outputs over manual plot inspection.
5. Preserve the distinction between observed catalog patterns and physical habitability claims.

## Recommended Next Research Steps

### 1. Data Quality and Provenance Audit

Create a data dictionary for the fields used in the analysis:

- `P_HABITABLE`
- `P_ESI`
- `P_DETECTION`
- `P_YEAR`
- `S_TYPE_TEMP`
- `P_MASS`
- `P_RADIUS`
- `P_ECCENTRICITY`
- `P_FLUX`
- `P_TEMP_EQUIL`
- `P_HABZONE_CON`
- `P_HABZONE_OPT`

For each field, document whether it is measured, derived, estimated, or catalog-assigned. This is the most important step before deeper statistical claims.

### 2. Missingness and Selection-Bias Analysis

Quantify missing values by detection method, stellar type, and habitability class. This should answer whether habitable candidates are being compared against the full catalog or only against the subset with enough measured physical parameters.

Recommended outputs:

- missingness heatmap by variable
- completeness table by detection method
- completeness table by `P_HABITABLE`
- comparison of original versus analysis-ready sample

### 3. Replace Visual Oversampling With Statistical Summaries

Keep oversampling only for visual readability. For research-grade analysis, add summaries that preserve original class counts:

- normalized proportions by detection method
- confidence intervals for class proportions
- effect-size summaries for `P_ESI`, radius, mass, flux, and eccentricity
- sensitivity checks with and without missing-value filtering

### 4. Integrate NASA Archive as a Comparative Dataset

Use the NASA Exoplanet Archive export to validate whether the PHL catalog patterns are stable against a second source. The first integration target should be a join between:

- PHL `P_NAME`
- NASA `pl_name`

Initial comparative questions:

- Which planets appear in both datasets?
- Which physical parameters disagree materially?
- Which PHL habitability candidates have current NASA measurements?
- Are catalog patterns driven by stale or missing values?

### 5. Candidate-Level Case Studies

After aggregate analysis, select a small number of planets labeled `P_HABITABLE` as case studies. For each candidate, compile the relevant stellar and planetary parameters, detection method, ESI, habitable-zone flags, and known uncertainties.

This will make the research more scientifically legible than aggregate plots alone.

### 6. Optional Predictive Modeling Only After Baselines

Do not train a habitability classifier until the descriptive baseline is stronger. If modeling is added later, frame it as predicting the catalog label, not true biological habitability.

Minimum baseline before modeling:

- documented data dictionary
- missingness report
- class-imbalance report
- train/test split by planet or system, not duplicated rows
- baseline model compared against simple rules using `P_ESI` and habitable-zone flags

## Near-Term Implementation Plan

1. Add a reproducible reporting script that saves figures to `reports/figures/`.
2. Add a notebook or markdown report that interprets each figure.
3. Add a data-quality module for required columns, missingness, and duplicate checks.
4. Add a PHL/NASA matching module.
5. Create a small `reports/research_notes.md` file summarizing current findings and limitations.
