from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="AstroBio Target Intelligence", layout="wide")
st.title("AstroBio Target Intelligence")

ranking_path = Path("reports/ranked_targets_v0.1.csv")
if not ranking_path.exists():
    st.warning("Run `make reproduce` or `make rank` before opening the dashboard.")
    st.stop()

targets = pd.read_csv(ranking_path)
st.caption(
    "Follow-up prioritization only. This dashboard does not claim habitability or life detection."
)

with st.sidebar:
    st.header("Filters")
    stellar_classes = sorted(targets.get("stellar_class", pd.Series(dtype=str)).dropna().unique())
    selected_classes = st.multiselect("Stellar class", stellar_classes, default=stellar_classes)
    max_distance = float(targets["sy_dist_pc"].max()) if "sy_dist_pc" in targets else 1000.0
    distance_limit = st.slider("Maximum distance (pc)", 0.0, max_distance, min(max_distance, 100.0))
    min_score = st.slider("Minimum final score", 0.0, 1.0, 0.0)

filtered = targets.copy()
if selected_classes and "stellar_class" in filtered:
    filtered = filtered[filtered["stellar_class"].isin(selected_classes)]
if "sy_dist_pc" in filtered:
    filtered = filtered[filtered["sy_dist_pc"].fillna(max_distance) <= distance_limit]
filtered = filtered[filtered["final_priority_score"].fillna(0) >= min_score]

st.subheader("Ranked Targets")
st.dataframe(filtered, use_container_width=True)
st.download_button(
    "Export filtered CSV",
    data=filtered.to_csv(index=False),
    file_name="filtered_ranked_targets.csv",
    mime="text/csv",
)

if not filtered.empty:
    top = filtered.iloc[0]
    interval_label = (
        f"{top.get('final_priority_score_p05', 0):.3f}-{top.get('final_priority_score_p95', 0):.3f}"
    )
    st.subheader("Top Target Card")
    cols = st.columns(4)
    cols[0].metric("Planet", top["pl_name"])
    cols[1].metric("Host", top["hostname"])
    cols[2].metric("Final score", f"{top['final_priority_score']:.3f}")
    cols[3].metric("Score p05-p95", interval_label)
    st.write(top.get("why_ranked_high", ""))
    st.info(top.get("data_caveats", "No caveats recorded."))

    chart_cols = st.columns(2)
    with chart_cols[0]:
        if {"incident_flux_derived", "pl_rade_rearth"}.issubset(filtered.columns):
            st.scatter_chart(
                filtered,
                x="incident_flux_derived",
                y="pl_rade_rearth",
                color="final_priority_score",
            )
    with chart_cols[1]:
        if {"physical_interest_score", "observability_score"}.issubset(filtered.columns):
            st.scatter_chart(
                filtered,
                x="physical_interest_score",
                y="observability_score",
                color="final_priority_score",
            )
