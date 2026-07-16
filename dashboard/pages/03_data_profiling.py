import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from dashboard.components.layout import set_page_config, apply_global_layout

from src.database.connection import get_engine


@st.cache_resource
def get_db_engine():
    return get_engine()


@st.cache_data(ttl=60)
def get_raw_data():
    engine = get_db_engine()
    try:
        # Fetch the raw dataset from PostgreSQL
        df = pd.read_sql("SELECT * FROM grants_raw", engine)

        # Apply UI censorship (partial masking) to sensitive columns for privacy
        keywords = [
            "NIK",
            "HP",
            "PHONE",
            "TELEPON",
            "EMAIL",
            "REKENING",
            "IJIN",
            "RAB",
            "USULAN",
            "KET",
        ]
        for col in df.columns:
            if any(kw in str(col).upper() for kw in keywords):
                df[col] = df[col].apply(
                    lambda x: (
                        f"{str(x).strip()[0]}***{str(x).strip()[-1]}"
                        if pd.notna(x) and len(str(x).strip()) > 2
                        else "***"
                        if pd.notna(x)
                        else x
                    )
                )
        return df
    except Exception:
        return pd.DataFrame()


df = get_raw_data()

set_page_config("Data Profiling")
apply_global_layout("Data Profiling")

st.markdown("<div class='h2-title'>Raw Data Profiling</div>", unsafe_allow_html=True)
st.markdown(
    "<p class='body-text'>Comprehensive inspection of the raw source dataset before any ETL cleaning operations.</p>",
    unsafe_allow_html=True,
)

if df.empty:
    st.error(
        "Failed to load raw dataset. The Excel file might be missing or corrupted."
    )
    st.stop()

# 1. Dataset Shape & Memory
c1, c2, c3, c4 = st.columns(4)
mem_usage = df.memory_usage(deep=True).sum() / (1024 * 1024)
duplicates = df.duplicated().sum()

with c1:
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Total Rows</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{df.shape[0]:,}</div></div>",
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Total Columns</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{df.shape[1]}</div></div>",
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Memory Usage</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{mem_usage:.2f} MB</div></div>",
        unsafe_allow_html=True,
    )
with c4:
    dup_color = "var(--danger)" if duplicates > 0 else "var(--success)"
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Duplicate Rows</div><div style='font-size: 24px; font-weight: 700; color: {dup_color};'>{duplicates:,}</div></div>",
        unsafe_allow_html=True,
    )

# 2. Schema and Missing Values Analysis
st.markdown(
    "<div class='h3-title' style='margin-top: 24px;'>Column Profiling & Data Types</div>",
    unsafe_allow_html=True,
)

profile_data = []
for col in df.columns:
    null_count = df[col].isna().sum()
    null_pct = (null_count / len(df)) * 100
    unique_count = df[col].nunique(dropna=True)

    # Infer true type
    inferred_type = str(df[col].dtype)
    if df[col].dtype == "object":
        try:
            pd.to_numeric(df[col].dropna())
            inferred_type = "numeric (mixed)"
        except:
            pass

    profile_data.append(
        {
            "Column Name": str(col),
            "Inferred Type": inferred_type,
            "Missing Values": null_count,
            "Missing %": f"{null_pct:.1f}%",
            "Unique Values": unique_count,
            "Sample Value": str(df[col].dropna().iloc[0])
            if not df[col].dropna().empty
            else "N/A",
        }
    )

st.dataframe(pd.DataFrame(profile_data), use_container_width=True, hide_index=True)

# 3. Visual Profiling
col_viz1, col_viz2 = st.columns(2, gap="large")

with col_viz1:
    st.markdown(
        "<div class='h3-title' style='margin-top: 24px;'>Null Value Heatmap</div>",
        unsafe_allow_html=True,
    )
    # Calculate nulls per column to make a quick bar chart instead of a heavy heatmap
    nulls = df.isna().sum()
    nulls = nulls[nulls > 0].sort_values(ascending=False)
    if not nulls.empty:
        fig_null = px.bar(
            x=nulls.index,
            y=nulls.values,
            labels={"x": "Column", "y": "Missing Count"},
            color_discrete_sequence=["#ef4444"],
        )
        fig_null.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="var(--text-main)",
            margin=dict(l=0, r=0, t=0, b=0),
            height=300,
        )
        st.plotly_chart(fig_null, use_container_width=True)
    else:
        st.success("No missing values found in the dataset.")

with col_viz2:
    st.markdown(
        "<div class='h3-title' style='margin-top: 24px;'>Numeric Distribution</div>",
        unsafe_allow_html=True,
    )
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if num_cols:
        selected_col = st.selectbox(
            "Select metric to plot", num_cols, label_visibility="collapsed"
        )
        fig_dist = px.histogram(
            df, x=selected_col, nbins=30, color_discrete_sequence=["#3b82f6"]
        )
        fig_dist.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="var(--text-main)",
            margin=dict(l=0, r=0, t=0, b=0),
            height=300,
        )
        st.plotly_chart(fig_dist, use_container_width=True)
    else:
        st.info("No purely numeric columns detected for distribution plotting.")

st.markdown(
    "<div class='h3-title' style='margin-top: 24px;'>Raw Data Preview</div>",
    unsafe_allow_html=True,
)
st.dataframe(df.head(100), use_container_width=True)
