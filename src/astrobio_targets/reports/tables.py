from __future__ import annotations

import pandas as pd

from astrobio_targets.io import markdown_table


def top20_cards_markdown(ranked: pd.DataFrame) -> str:
    sections = ["# Top 20 Target Cards"]
    columns = [
        "rank",
        "pl_name",
        "hostname",
        "final_priority_score",
        "final_priority_score_p05",
        "final_priority_score_p95",
        "physical_interest_score",
        "observability_score",
        "data_quality_score",
        "why_ranked_high",
        "data_caveats",
    ]
    for _, row in ranked.head(20).iterrows():
        interval_text = (
            f"{row.get('final_priority_score_p05', 0):.3f} to "
            f"{row.get('final_priority_score_p95', 0):.3f}"
        )
        sections.append(
            f"""## {int(row["rank"])}. {row["pl_name"]}

- Host: {row.get("hostname", "")}
- Final score: {row.get("final_priority_score", 0):.3f}
- Score interval p05-p95: {interval_text}
- Physical score: {row.get("physical_interest_score", 0):.3f}
- Observability score: {row.get("observability_score", 0):.3f}
- Data quality score: {row.get("data_quality_score", 0):.3f}
- Why high: {row.get("why_ranked_high", "")}
- Caveats: {row.get("data_caveats", "")}
"""
        )
    table = markdown_table(ranked[[column for column in columns if column in ranked]].head(20))
    sections.append("## Summary Table\n\n" + table)
    return "\n".join(sections)
