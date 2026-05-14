# PHL Statistical Summaries

These summaries preserve the original PHL class counts and avoid interpreting
oversampling as new evidence.

## Habitability Class Proportions

| class | count | proportion | ci95_low | ci95_high |
| --- | --- | --- | --- | --- |
| 0.0 | 3993.0 | 0.9864130434782608 | 0.9828466741553316 | 0.98997941280119 |
| 1.0 | 21.0 | 0.0051877470355731 | 0.0029746738416181 | 0.0074008202295281 |
| 2.0 | 34.0 | 0.008399209486166 | 0.0055878041927325 | 0.0112106147795994 |

## Original vs Analysis-Ready Sample

| sample | row_count |
| --- | --- |
| phl_original | 4048 |
| ranked_analysis_ready | 237 |

Effect-size summaries are saved to `reports/phl_effect_size_summary.csv`.
Sensitivity to missing-value filtering is represented by the comparison between
the full PHL catalog and the ranked analysis-ready sample.
