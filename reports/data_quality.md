# Data Quality

Rows: 6286

## Missingness by Detection Method

| discoverymethod | row_count | pl_rade_rearth_missing_fraction | pl_bmasse_mearth_missing_fraction | pl_insol_searth_missing_fraction | pl_eqt_k_missing_fraction | st_teff_k_missing_fraction | st_rad_rsun_missing_fraction | st_mass_msun_missing_fraction | sy_dist_pc_missing_fraction | sy_jmag_missing_fraction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Astrometry | 6 | 0.0 | 0.0 | 1.0 | 1.0 | 0.16666666666666666 | 0.16666666666666666 | 0.0 | 0.0 | 0.0 |
| Disk Kinematics | 1 | 0.0 | 0.0 | 1.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Eclipse Timing Variations | 17 | 0.11764705882352941 | 0.0 | 1.0 | 1.0 | 0.058823529411764705 | 0.4117647058823529 | 0.0 | 0.058823529411764705 | 0.11764705882352941 |
| Imaging | 97 | 0.041237113402061855 | 0.030927835051546393 | 1.0 | 0.35051546391752575 | 0.09278350515463918 | 0.1958762886597938 | 0.08247422680412371 | 0.061855670103092786 | 0.061855670103092786 |
| Microlensing | 278 | 0.0 | 0.0 | 1.0 | 0.9820143884892086 | 0.9784172661870504 | 0.9964028776978417 | 0.0 | 0.007194244604316547 | 0.9820143884892086 |
| Orbital Brightness Modulation | 9 | 0.3333333333333333 | 0.3333333333333333 | 0.8888888888888888 | 0.8888888888888888 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Pulsar Timing | 8 | 0.25 | 0.0 | 1.0 | 1.0 | 0.875 | 1.0 | 0.0 | 0.25 | 0.875 |
| Pulsation Timing Variations | 2 | 0.0 | 0.0 | 1.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Radial Velocity | 1180 | 0.03135593220338983 | 0.000847457627118644 | 0.8728813559322034 | 0.8288135593220339 | 0.001694915254237288 | 0.005084745762711864 | 0.0 | 0.000847457627118644 | 0.00847457627118644 |
| Transit | 4647 | 0.00021519259737465033 | 0.004949429739616957 | 0.08779857972885732 | 0.05487411233053583 | 0.00043038519474930065 | 0.0 | 0.00021519259737465033 | 0.0032278889606197547 | 0.001936733376371853 |
| Transit Timing Variations | 41 | 0.024390243902439025 | 0.024390243902439025 | 0.6097560975609756 | 0.4634146341463415 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

## Physical Range Checks

| column | missing_count | below_min_count | above_max_count | minimum | maximum |
| --- | --- | --- | --- | --- | --- |
| pl_rade_rearth | 50 | 0 | 0 | 0.1 | 100.0 |
| pl_bmasse_mearth | 31 | 0 | 0 | 0.001 | 10000.0 |
| pl_orbsmax_au | 426 | 0 | 13 | 0.001 | 1000.0 |
| pl_insol_searth | 1880 | 0 | 0 | 0.0 | 100000.0 |
| pl_eqt_k | 1601 | 0 | 0 | 1.0 | 5000.0 |
| st_teff_k | 294 | 3 | 2 | 1000.0 | 50000.0 |
| st_rad_rsun | 318 | 0 | 0 | 0.01 | 1000.0 |
| st_mass_msun | 9 | 1 | 0 | 0.01 | 100.0 |
| sy_dist_pc | 27 | 0 | 0 | 0.0 | 100000.0 |

No row is removed during validation. Missingness and range concerns are carried
forward as flags and score penalties.
