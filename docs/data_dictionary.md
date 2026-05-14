# Data Dictionary

| Field | Meaning | Type |
|---|---|---|
| `pl_name` | Planet name | Imported |
| `hostname` | Host-star name | Imported |
| `pl_rade_rearth` | Planet radius in Earth radii | Imported/normalized |
| `pl_bmasse_mearth` | Planet mass in Earth masses | Imported/normalized |
| `pl_insol_searth` | Catalog incident flux in Earth units | Imported |
| `incident_flux_derived` | Preferred incident flux, catalog or derived | Derived |
| `equilibrium_temperature_derived_k` | Preferred equilibrium temperature proxy | Imported/derived |
| `st_spectype` | Stellar spectral type | Imported |
| `st_teff_k` | Stellar effective temperature in Kelvin | Imported |
| `hwc_conservative_match` | Weak PHL/HWC-style conservative benchmark flag | Benchmark |
| `hwc_optimistic_match` | Weak PHL/HWC-style optimistic benchmark flag | Benchmark |
| `physical_interest_score` | Physical target-priority component | Derived |
| `observability_score` | Observability target-priority component | Derived |
| `data_quality_score` | Completeness and uncertainty component | Derived |
| `final_priority_score` | Weighted final follow-up priority score | Derived |
