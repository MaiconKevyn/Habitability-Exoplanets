# Scientific Publication Plan

## Scientific Positioning

This project should not compete with established exoplanet catalogs by trying to
be another general-purpose list of known planets. NASA Exoplanet Archive,
exoplanet.eu, PHL/Habitable Worlds Catalog, and NASA Eyes on Exoplanets already
serve that role.

The scientific contribution should be a reproducible method for **uncertainty-
aware, data-quality-aware target prioritization**.

Recommended thesis:

> A reproducible framework for prioritizing potentially temperate M/K-dwarf
> exoplanets for atmospheric and astrobiological follow-up by jointly modeling
> physical interest, observability, data quality, provenance, and ranking
> stability under measurement uncertainty.

The project must avoid claims that it detects habitability or life. It should
frame its output as a transparent follow-up priority ranking.

## Core Scientific Question

How does explicit incorporation of measurement uncertainty, data provenance,
data completeness, and observability alter the prioritization of potentially
temperate M/K-dwarf exoplanets compared with rankings based only on habitable
zone membership, point-estimate physical metrics, or catalog inclusion?

## Why This Can Be Scientific

The current project already has useful ingredients:

- reproducible NASA Exoplanet Archive ingestion;
- saved ADQL query and provenance manifests;
- normalized physical and stellar features;
- M/K-star potentially temperate candidate filtering;
- physical-interest, observability, uncertainty, and data-quality components;
- weak comparison against PHL/HWC-style labels;
- uncertainty intervals and ranking-stability artifacts;
- explainable target cards and audit notes;
- a frontend for inspecting ranking decisions.

The publishable value comes from turning these ingredients into a defensible
method and evaluation, not from the UI alone.

## Intended Novelty

The strongest differentiators should be:

1. **Ranking Stability Under Uncertainty**
   Use Monte Carlo sampling from measurement uncertainty to estimate score
   distributions, rank distributions, top-k stability, and robust shortlist
   membership.

2. **Data-Quality-Aware Prioritization**
   Penalize or flag targets whose apparent scientific interest depends on
   missing, derived, low-provenance, or weakly constrained quantities.

3. **Multiobjective Follow-up Trade-off**
   Separate physical interest from observability and data quality instead of
   collapsing everything into an opaque score.

4. **Ranking Disagreement Analysis**
   Compare the framework against existing catalog-style selections and show
   which targets move up or down, and why.

5. **Reproducible Target Cards**
   Produce per-target explanations with scores, uncertainty, caveats, quality
   flags, and source references.

## What Not To Claim

Avoid these claims:

- that the project finds habitable planets;
- that the score is a probability of life;
- that the top-ranked targets are confirmed habitable worlds;
- that catalog values are physically homogeneous without caveats;
- that weak labels from habitability catalogs are ground truth.

Use these claims instead:

- target prioritization;
- follow-up interest;
- potentially temperate candidates;
- ranking under uncertainty;
- data-quality-aware shortlist;
- observability-informed candidate selection.

## Proposed Paper Title

Primary option:

> Uncertainty-Aware Prioritization of Temperate M/K-Dwarf Exoplanets for
> Atmospheric Follow-up

Alternative:

> A Reproducible Data-Quality-Aware Ranking Framework for Astrobiological
> Exoplanet Target Selection

## Proposed Paper Contributions

1. A reproducible pipeline from NASA Exoplanet Archive data to a ranked M/K-dwarf
   potentially temperate target list.
2. A transparent composite score decomposed into physical interest,
   observability, data quality, and uncertainty penalty.
3. A Monte Carlo ranking-stability analysis that reports score intervals,
   rank intervals, and top-k stability.
4. A comparison with existing habitability-oriented catalogs and common
   observability metrics.
5. A set of explainable target cards and a web explorer as supplementary
   material.

## Required Experiments

### 1. Dataset Freeze

Create a tagged dataset snapshot:

- raw NASA Exoplanet Archive cache;
- ADQL query;
- normalized catalog;
- final ranked target table;
- final manifest with checksums;
- generated figures and tables.

Success criterion: another researcher can reproduce the same target list from
the cached data and manifest.

### 2. Monte Carlo Ranking Robustness

For every candidate with measurement uncertainties:

- sample physical and stellar quantities;
- recompute derived metrics;
- recompute score components;
- estimate score percentiles;
- estimate rank percentiles;
- estimate probability of remaining in top 10, top 20, and top 50.

Success criterion: the paper can distinguish high-score fragile targets from
high-score stable targets.

### 3. Weight Sensitivity

Vary score weights across plausible regimes:

- physical-interest-heavy;
- observability-heavy;
- data-quality-heavy;
- uncertainty-averse;
- balanced baseline.

Success criterion: report which targets are robust across scoring assumptions
and which are artifacts of one weighting choice.

### 4. Catalog And Metric Comparison

Compare the resulting ranking against:

- HWC/PHL-style habitability labels;
- habitable-zone membership;
- TSM/ESM or related observability proxies;
- recent rocky/habitable-zone target catalogs where available.

Success criterion: provide a ranking-disagreement table with explanations for
major divergences.

### 5. Ablation Study

Run ranking variants:

- without uncertainty penalty;
- without data-quality penalty;
- without observability;
- physical metrics only;
- observability metrics only.

Success criterion: quantify how each component changes the top-k shortlist.

### 6. Target Card Validation

For the top 20 and selected disagreement cases, generate target cards with:

- score decomposition;
- uncertainty interval;
- rank stability;
- caveats;
- provenance;
- reason for rank movement.

Success criterion: every highlighted target has a defensible explanation that a
reader can inspect without reading code.

## Candidate Analyses To Highlight

The paper should not only list the top targets. It should explain categories:

- targets that are high-scoring and stable;
- targets that are physically interesting but observationally difficult;
- targets that are observable but scientifically less compelling;
- targets that are popular in habitability catalogs but fragile under
  uncertainty or data-quality penalties;
- targets that are under-emphasized by catalog-style lists but robust in this
  framework.

## Proposed Paper Structure

1. **Introduction**
   Motivate target prioritization for atmospheric follow-up and astrobiology.

2. **Related Work**
   Discuss exoplanet catalogs, habitable-zone catalogs, observability metrics,
   and follow-up target selection.

3. **Data**
   Describe NASA Exoplanet Archive source data, cached snapshot, query,
   filtering, and known limitations of composite catalog values.

4. **Methods**
   Define candidate filtering, derived metrics, score components, uncertainty
   propagation, ranking stability, and data-quality flags.

5. **Results**
   Present final target ranking, robust shortlist, score distributions,
   uncertainty intervals, and top-k stability.

6. **Comparison And Ablation**
   Compare against catalog-style selections and show how each scoring component
   changes the shortlist.

7. **Discussion**
   Interpret scientific implications, limitations, and practical follow-up use.

8. **Data And Code Availability**
   Document repository, manifests, artifacts, and UI supplement.

9. **Conclusion**
   Summarize the value of uncertainty-aware and data-quality-aware target
   prioritization.

## Role Of The UI

The frontend is not the scientific contribution by itself. Its role is:

- inspect ranked targets;
- explain score decomposition;
- show caveats and provenance;
- explore ranking disagreement;
- support reproducibility and communication;
- serve as supplementary material for a paper or project page.

The UI should remain aligned with the scientific guardrail: it is a target
prioritization explorer, not a habitability detector.

## Immediate Roadmap

### Phase 1: Scientific Hardening

- freeze current dataset snapshot;
- ensure all required columns have documented units;
- add schema validation for final ranking artifacts;
- improve caveat handling for derived and missing values.

### Phase 2: Ranking Robustness

- implement Monte Carlo uncertainty propagation;
- compute rank stability for top 10, top 20, and top 50;
- add uncertainty-aware plots and tables.

### Phase 3: Comparative Evaluation

- compare with HWC/PHL-style candidates;
- compare with TSM/ESM-only prioritization;
- compare with recent rocky/habitable-zone target lists;
- produce ranking-disagreement report.

### Phase 4: Paper Artifacts

- generate paper-ready tables;
- generate figures for ranking sensitivity, stability, and disagreement;
- update preprint draft;
- prepare supplementary CSV/JSON files;
- publish an archived release.

### Phase 5: UI As Supplement

- add ranking-disagreement view;
- add uncertainty stability view;
- add paper figure links;
- add downloadable target cards.

## Success Criteria For A Publishable Version

The project is paper-ready when it can answer:

- Which targets are robustly high-priority under uncertainty?
- Which targets are sensitive to missing data or low-provenance values?
- How does the ranking differ from catalog-style habitability lists?
- Which score components drive each major ranking decision?
- Can the full result be reproduced from cached data and manifests?

If those questions are answered with tables, figures, code, and artifacts, the
project has a defensible scientific contribution.
