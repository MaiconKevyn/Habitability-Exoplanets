# Habitability Exoplanets

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Pandas](https://img.shields.io/badge/pandas-data%20analysis-150458.svg)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/matplotlib-scientific%20plots-11557c.svg)](https://matplotlib.org/)
[![Plotly](https://img.shields.io/badge/plotly-interactive%20visualization-3F4F75.svg)](https://plotly.com/python/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-resampling-F7931E.svg)](https://scikit-learn.org/)
[![Dataset](https://img.shields.io/badge/dataset-PHL%20Exoplanet%20Catalog%202019-1f6f8b.svg)](https://phl.upr.edu/projects/habitable-exoplanets-catalog)

> An observational astrobiology analysis pipeline for examining how cataloged habitability indicators are distributed as a function of detection method, stellar spectral type, and planetary physical parameters.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Configuration](#configuration)
  - [Running the Analysis](#running-the-analysis)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Official Source Websites](#official-source-websites)
- [Scientific References](#scientific-references)
- [Scientific Intent](#scientific-intent)
- [Methodological Notes](#methodological-notes)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## Overview
**Habitability Exoplanets** is an exploratory data analysis project in exoplanet science and astrobiology focused on **habitability proxies**. The repository processes a consolidated exoplanet catalog, inspects the distribution of the `P_HABITABLE` variable, and generates visualizations to examine its association with:

- detection method (`P_DETECTION`)
- host-star spectral type (`S_TYPE_TEMP`)
- Earth Similarity Index (`P_ESI`)
- planetary mass, radius, and orbital eccentricity
- radiative and thermal variables derived in the catalog

The codebase originated as an exploratory notebook and was reorganized into modular Python scripts. Scientifically, the code does **not** establish true planetary habitability. Its actual purpose is to investigate how a **catalog-level habitability label behaves within an observational parameter space shaped by selection effects, catalog assumptions, and severe class imbalance**.

### Key Scientific Goals
- **Characterize class imbalance** between non-habitable planets and planets labeled as conservatively or optimistically habitable.
- **Examine observational bias** introduced by dominant detection techniques, especially `Transit` and `Radial Velocity`.
- **Relate cataloged habitability to physical proxies** such as `P_ESI`, `P_MASS`, `P_RADIUS`, and `P_ECCENTRICITY`.
- **Contextualize habitability by stellar environment**, using spectral class as an approximation of host-star radiative regime.
- **Separate exploratory description from causal inference**: the repository visualizes structure present in the catalog, but does not estimate physical truth about life-bearing worlds.

## Features
- **Modular data loading** with separate loaders for the main PHL catalog and an auxiliary NASA Exoplanet Archive export.
- **Validated data ingestion** for required catalog columns and source-specific parsing.
- **Oversampling-based class balancing** of `P_HABITABLE` to reduce the visual dominance of the majority class.
- **Habitability distribution plots** before and after resampling.
- **Detection-method heatmap over time** to inspect the historical growth of major observational techniques.
- **Habitability vs detection-method plots** focused on `Transit` and `Radial Velocity`.
- **Habitability vs stellar spectral type plots** to inspect concentration patterns across F, G, K, and M host stars.
- **Interactive scatter plots** comparing `P_ESI` against selected planetary parameters.
- **Testable plotting functions** that can display figures interactively or return figure objects for reproducible reporting.

## Architecture
```text
PHL Exoplanet Catalog 2019
            |
            v
    pandas data loading
            |
            v
  class distribution inspection
            |
            v
  oversampling of P_HABITABLE
            |
            v
   exploratory visualization layer
            |
            +--> bar plot: habitability distribution
            +--> heatmap: detection method vs year
            +--> count plots: habitability vs detection
            +--> count plots: habitability vs stellar spectral type
            +--> interactive scatter: P_ESI vs mass/radius/eccentricity
```

## Technology Stack
| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Language** | Python | Analysis pipeline orchestration |
| **Tabular Processing** | Pandas | Catalog ingestion and transformation |
| **Resampling** | Scikit-Learn | Oversampling minority habitability classes |
| **Static Visualization** | Matplotlib | Core scientific plotting |
| **Statistical Plotting** | Seaborn | Heatmaps and categorical counts |
| **Interactive Visualization** | Plotly Express | Interactive `P_ESI` scatter plots |
| **Primary Dataset** | PHL Exoplanet Catalog 2019 | Main source of planetary and stellar variables |
| **Auxiliary Dataset** | NASA Exoplanet Archive export | Supplementary dataset for future extensions |

## Project Structure
```bash
Habitability-Exoplanets/
├── data/
│   ├── confirmed.csv                    # NASA Exoplanet Archive export
│   └── phl_exoplanet_catalog_2019.csv   # Main catalog used by the pipeline
├── src/
│   ├── data_loader.py                   # Data loading and oversampling logic
│   ├── visualizations.py                # Plotting functions
│   └── main.py                          # Main analysis entry point
├── tests/
│   ├── test_data_loader.py              # Loader and balancing checks
│   └── test_visualizations.py           # Figure-generation checks
├── GOAL.md                              # Research direction and next steps
├── requirements.txt                     # Project dependencies
├── LICENSE                              # MIT license
└── README.md                            # This file
```

## Getting Started
### Prerequisites
- **Python**: 3.10 or higher
- **pip**: for dependency installation
- **Graphical backend**: required to display Matplotlib windows and Plotly figures locally

### Installation
1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Habitability-Exoplanets.git
cd Habitability-Exoplanets
```

2. **Create a virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Configuration
The project does not require API keys or mandatory environment variables. Operational requirements are local:

- keep the `data/` directory structure unchanged
- run scripts from the repository root
- use an environment capable of rendering local plots

### Running the Analysis
Run the main pipeline:

```bash
python3 src/main.py
```

The script:
- loads `phl_exoplanet_catalog_2019.csv`
- prints structural information about the main `DataFrame`
- plots the original `P_HABITABLE` distribution
- oversamples minority classes
- generates the exploratory visualizations defined by the project

Run the validation suite:

```bash
python3 -m unittest discover
```

## Usage
### Expected Outputs
Running the pipeline should produce:

- **one bar chart** for the original `P_HABITABLE` distribution
- **one bar chart** for the oversampled class distribution
- **one heatmap** of year versus detection method
- **count plots** relating `P_HABITABLE` to detection method
- **count plots** relating `P_HABITABLE` to stellar spectral type
- **three interactive scatter plots** of `P_ESI` against mass, radius, and eccentricity

### Interpreting the Main Variable
The repository treats `P_HABITABLE` as:

- `0`: non-habitable
- `1`: conservatively habitable
- `2`: optimistically habitable

These values are **not generated by the code**. They are inherited from the source catalog and used here as an external analytical label.

## Data Sources
### 1. PHL Exoplanet Catalog 2019
Main file used in the current pipeline:

- `data/phl_exoplanet_catalog_2019.csv`
- dataset family: PHL's Exoplanets Catalog (`PHL-EC`)
- catalog version aligned with the official `20191205` release

Variables directly relevant to the analysis:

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

### 2. NASA Exoplanet Archive Export
Auxiliary file present in the repository:

- `data/confirmed.csv`
- local file header indicates it was generated by the NASA Exoplanet Archive on **August 30, 2023**

Its loader exists in `src/data_loader.py`, but the file is **not part of the current main execution path** in `src/main.py`. It should be viewed as supporting material for future comparative or extended analyses.

## Official Source Websites
### 1. PHL's Exoplanets Catalog
Official catalog page for the main dataset used by this repository:

- Website: <https://phl.upr.edu/projects/habitable-exoplanets-catalog/hec-data-of-potentially-habitable-worlds/phls-exoplanets-catalog>
- Relevance to this project:
  - documents the `PHL-EC` dataset structure
  - states that the catalog contains observed and modeled parameters for confirmed exoplanets
  - explicitly defines fields used in this repository such as `P_HABITABLE`, `P_ESI`, `P_DETECTION`, `P_FLUX`, `P_TEMP_EQUIL`, `S_TYPE_TEMP`, `P_HABZONE_CON`, and `P_HABZONE_OPT`
  - notes that the catalog is suitable for visualization and statistical analysis, while measured versus modeled values should be checked against the original literature for research use

### 2. Habitable Exoplanets Catalog
Official overview page for the broader PHL habitability-screening effort:

- Website: <https://phl.upr.edu/hec>
- Relevance to this project:
  - describes the catalog as a database that identifies, classifies, and compares potentially habitable exoplanets
  - provides the conceptual context for why this repository treats habitability as a cataloged screening label rather than a direct measurement

### 3. NASA Exoplanet Archive
Official archive site and documentation for the auxiliary NASA-based export included in the repository:

- Website: <https://exoplanetarchive.ipac.caltech.edu/>
- Overview and holdings: <https://exoplanetarchive.ipac.caltech.edu/docs/intro.html>
- Legacy confirmed-planets table documentation: <https://exoplanetarchive.ipac.caltech.edu/docs/API_exoplanet_columns.html>
- Relevance to this project:
  - the local `data/confirmed.csv` file was generated from the NASA Exoplanet Archive
  - the archive documentation explains the role of the archive as an exoplanet and stellar data service
  - current NASA documentation notes that the legacy Confirmed Planets table has been retired and recommends the `PS` or `PSCompPars` tables for current work

## Scientific References
The code does not directly re-implement the full physical models from the papers below, but the variables and interpretations used in this repository are closely aligned with them.

### 1. Earth Similarity Index and Habitability Screening
- Schulze-Makuch, D. et al. (2011). *A Two-Tiered Approach to Assessing the Habitability of Exoplanets*. **Astrobiology**, 11(10), 1041-1052.
- DOI: <https://doi.org/10.1089/ast.2010.0592>
- Why it matters here:
  - this paper introduces the **Earth Similarity Index (ESI)** used conceptually by the `P_ESI` field in the catalog
  - it frames habitability assessment as a screening problem based on observable planetary properties

### 2. Habitable Zone Boundaries and Conservative vs Optimistic Framing
- Kopparapu, R. K. et al. (2013). *Habitable Zones around Main-sequence Stars: New Estimates*. **The Astrophysical Journal**, 765(2), 131.
- DOI: <https://doi.org/10.1088/0004-637X/765/2/131>
- ADS entry: <https://ui.adsabs.harvard.edu/abs/2013ApJ...765..131K/abstract>
- Why it matters here:
  - this paper is closely aligned with the **conservative versus optimistic habitable-zone** language reflected by fields such as `P_HABITABLE`, `P_HABZONE_CON`, and `P_HABZONE_OPT`
  - it motivates the use of stellar flux and habitable-zone boundaries in exoplanet habitability screening

### 3. Classical Habitable Zone Theory
- Kasting, J. F., Whitmire, D. P., and Reynolds, R. T. (1993). *Habitable Zones around Main Sequence Stars*. **Icarus**, 101(1), 108-128.
- DOI: <https://doi.org/10.1006/icar.1993.1010>
- ADS entry: <https://ui.adsabs.harvard.edu/abs/1993Icar..101..108K/abstract>
- Why it matters here:
  - this is the foundational reference behind modern habitable-zone reasoning
  - it provides the theoretical background for interpreting host-star type, stellar flux, and orbital placement in relation to surface liquid-water habitability

### 4. NASA Exoplanet Archive as a Scientific Data Service
- Akeson, R. L. et al. (2013). *The NASA Exoplanet Archive: Data and Tools for Exoplanet Research*. **Publications of the Astronomical Society of the Pacific**, 125(930), 989-999.
- DOI: <https://doi.org/10.1086/672273>
- ADS entry: <https://ui.adsabs.harvard.edu/abs/2013PASP..125..989A/abstract>
- Why it matters here:
  - this is the standard archival reference describing the NASA Exoplanet Archive as a curated exoplanet data service
  - it supports the provenance of the auxiliary NASA-based dataset bundled in this repository

### 5. Additional PHL Context
- NASA Astrobiology feature: *Introducing the Habitable Exoplanets Catalog*.
- Website: <https://astrobiology.nasa.gov/news/introducing-the-habitable-exoplanets-catalog/>
- Why it matters here:
  - this page explicitly connects the PHL catalog to ESI-based habitability ranking and related classification schemes
  - it is useful as historical context for the catalog logic represented in the fields used by this repository

## Scientific Intent
The scientific value of the repository lies in making several central questions in observational astrobiology explicit:

### 1. Habitability as a Catalog Proxy
The project works from the premise that cataloged "habitability" is a **derived proxy**, based on astrophysical criteria and prior modeling, rather than a direct empirical measurement of biospheric viability.

### 2. Instrument-Driven Selection Effects
Because most confirmed exoplanets have been detected through `Transit` or `Radial Velocity`, the observed sample is not neutral. The project is designed to reveal how these observational filters shape the apparent distribution of habitable candidates.

### 3. The Role of the Earth Similarity Index
By plotting `P_ESI` against mass, radius, and eccentricity, the analysis probes whether planets labeled as more habitable occupy regions of parameter space that are closer to Earth-like regimes.

### 4. Stellar Context of Habitability
The comparison against `S_TYPE_TEMP` reflects a physically motivated question: around which host-star classes do cataloged habitable candidates cluster, and to what extent is that pattern astrophysical versus observational.

### 5. Exploration Rather Than Prediction
Although class rebalancing is applied, the repository does not train a classifier or infer a predictive habitability model. Its scientific function is therefore **descriptive and exploratory**, not predictive.

## Methodological Notes
### Class Imbalance
The main catalog is strongly imbalanced. In the current dataset:

- `0`: 3993 objects
- `1`: 21 objects
- `2`: 34 objects

This imbalance explains why oversampling is introduced before several visual comparisons.

### Why Oversampling Appears Here
The `balance_dataset()` function replicates minority-class samples until they match the size of class `0`. This improves the readability of class-based plots, but **does not create new information** and should not be interpreted as a definitive statistical correction.

### Catalog-Level Interpretation
All visible relationships should be interpreted as properties of the **observed and labeled catalog**, not necessarily of the true galactic exoplanet population.

## Limitations
- **This is not a causal inference model** of planetary habitability.
- **No formal uncertainty quantification** or confidence intervals are computed.
- **Selection biases are not explicitly corrected** in a statistical sense.
- **Habitability labels are inherited** from the catalog rather than derived inside the repository.
- **Important physical variables contain missing values**, including mass, radius, and eccentricity.
- **Oversampling is used for visual balancing only**, which can distort intuition if interpreted without methodological context.

## Contributing
Technical and scientific contributions are welcome, especially in areas such as:

- systematic integration between the PHL and NASA catalogs
- addition of statistical tests and uncertainty metrics
- expanded figures using habitable-zone, flux, and equilibrium-temperature cuts
- clearer documentation of the astrophysical assumptions behind `P_HABITABLE` and `P_ESI`

## License
This project is licensed under the **MIT License**. See the `LICENSE` file for the full terms.

## Acknowledgments
- **PHL Exoplanet Catalog / Habitable Exoplanets Catalog** for consolidating the planetary indicators used in this study.
- **NASA Exoplanet Archive** for providing confirmed exoplanet observational data.
- The broader **exoplanet science and astrobiology community**, whose theoretical and observational work underpins the habitability proxies represented in the catalog.
