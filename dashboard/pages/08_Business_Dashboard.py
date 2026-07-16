import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
import numpy as np
import plotly.express as px
from dashboard.components.layout import set_page_config, apply_global_layout
from dashboard.services.data_reader import load_processed_data

set_page_config("Business Dashboard Workspace")
apply_global_layout("Business Dashboard")

st.markdown(
    "<div class='h2-title'>Executive Business Insights</div>", unsafe_allow_html=True
)
st.markdown(
    "<p class='body-text'>Drill-down analytics and KPIs derived from the production data warehouse.</p>",
    unsafe_allow_html=True,
)

df = load_processed_data()

if df.empty:
    st.warning("No data available in data warehouse.")
    st.stop()

# Auto-detect column types for dynamic charting
cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
num_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# If there is no specific budget column, fallback to the first numeric column
budget_col = (
    "Anggaran yang Diajukan"
    if "Anggaran yang Diajukan" in df.columns
    else (num_cols[0] if num_cols else None)
)
category_col = (
    "Kategori" if "Kategori" in df.columns else (cat_cols[0] if cat_cols else None)
)

# --- GLOBAL FILTERS ---
st.markdown("<div class='h3-title'>Global Filters</div>", unsafe_allow_html=True)
col_f1, col_f2 = st.columns(2)
filtered_df = df.copy()

with col_f1:
    if category_col:
        selected_cat = st.multiselect(
            "Filter by Category", df[category_col].dropna().unique()
        )
        if selected_cat:
            filtered_df = filtered_df[filtered_df[category_col].isin(selected_cat)]

# --- KPIS ---
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Total Proposals</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{len(filtered_df):,}</div></div>",
        unsafe_allow_html=True,
    )
with c2:
    if budget_col:
        budget_total = filtered_df[budget_col].sum()
        st.markdown(
            f"<div class='workspace-panel'><div class='caption-text'>Total Budget</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>Rp {budget_total:,.0f}</div></div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<div class='workspace-panel'><div class='caption-text'>Total Budget</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>N/A</div></div>",
            unsafe_allow_html=True,
        )
with c3:
    if category_col:
        st.markdown(
            f"<div class='workspace-panel'><div class='caption-text'>Active Categories</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{filtered_df[category_col].nunique()}</div></div>",
            unsafe_allow_html=True,
        )

# --- CHARTS ---
col_chart1, col_chart2 = st.columns(2, gap="large")

with col_chart1:
    st.markdown(
        "<div class='h3-title' style='margin-top: 24px;'>Distribution by Category (Bar)</div>",
        unsafe_allow_html=True,
    )
    if category_col:
        counts = filtered_df[category_col].value_counts().reset_index()
        counts.columns = [category_col, "Count"]
        fig = px.bar(counts, x=category_col, y="Count", color=category_col)
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="var(--text-main)",
        )
        st.plotly_chart(fig, use_container_width=True)

with col_chart2:
    st.markdown(
        "<div class='h3-title' style='margin-top: 24px;'>Budget Allocation (Pie)</div>",
        unsafe_allow_html=True,
    )
    if category_col and budget_col:
        alloc = filtered_df.groupby(category_col)[budget_col].sum().reset_index()
        fig2 = px.pie(alloc, values=budget_col, names=category_col, hole=0.4)
        fig2.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="var(--text-main)",
        )
        st.plotly_chart(fig2, use_container_width=True)

# Top 10 Table
st.markdown(
    "<div class='h3-title' style='margin-top: 24px;'>Top 10 Proposals by Budget</div>",
    unsafe_allow_html=True,
)
if budget_col:
    top_10 = filtered_df.nlargest(10, budget_col)
    st.dataframe(top_10, use_container_width=True)
