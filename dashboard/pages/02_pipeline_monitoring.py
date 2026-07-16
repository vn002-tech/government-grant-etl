import sys
from pathlib import Path
from datetime import datetime
import pandas as pd
import plotly.express as px

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
from dashboard.components.layout import set_page_config, apply_global_layout
from dashboard.services.benchmark_reader import load_benchmark
from dashboard.services.lineage_reader import load_lineage

set_page_config("Pipeline Monitor")
apply_global_layout("Pipeline Monitor")

st.markdown(
    "<div class='h2-title'>Pipeline Monitor (Airflow Style)</div>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p class='body-text'>Real-time execution timelines, stage bottlenecks, and resource utilization.</p>",
    unsafe_allow_html=True,
)

metrics_list = load_benchmark()
latest_bench = (
    metrics_list[-1] if isinstance(metrics_list, list) and metrics_list else {}
)

lineage_data = load_lineage()

# Process lineage for stage durations
stages = []
for filename, data in lineage_data.items():
    stage_name = data.get("stage", "unknown").replace("_Sheet1", "")
    ts_str = data.get("timestamp")
    if ts_str:
        try:
            stages.append(
                {
                    "Stage": stage_name.capitalize(),
                    "Timestamp": datetime.fromisoformat(ts_str),
                }
            )
        except:
            pass

stages.sort(key=lambda x: x["Timestamp"])

# Create Gantt Data
gantt_data = []
if stages:
    start_time = stages[0]["Timestamp"]
    for i, stg in enumerate(stages):
        end_time = (
            stages[i + 1]["Timestamp"]
            if i + 1 < len(stages)
            else stg["Timestamp"] + pd.Timedelta(seconds=1)
        )
        gantt_data.append(
            {
                "Task": stg["Stage"],
                "Start": stg["Timestamp"],
                "Finish": end_time,
                "Duration (s)": (end_time - stg["Timestamp"]).total_seconds(),
            }
        )

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Total Pipeline Runtime</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{latest_bench.get('execution_time_sec', 0):.2f}s</div></div>",
        unsafe_allow_html=True,
    )
with c2:
    cpu = latest_bench.get("cpu_percent", 0)
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Peak CPU Utilization</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{cpu}%</div></div>",
        unsafe_allow_html=True,
    )
with c3:
    mem = latest_bench.get("peak_memory_mb", 0)
    st.markdown(
        f"<div class='workspace-panel'><div class='caption-text'>Peak Memory</div><div style='font-size: 24px; font-weight: 700; color: var(--text-main);'>{mem} MB</div></div>",
        unsafe_allow_html=True,
    )

st.markdown(
    "<div class='h3-title' style='margin-top: 24px;'>Execution Timeline (Gantt)</div>",
    unsafe_allow_html=True,
)

if gantt_data:
    df_gantt = pd.DataFrame(gantt_data)
    fig = px.timeline(
        df_gantt,
        x_start="Start",
        x_end="Finish",
        y="Task",
        color="Task",
        title="Stage Execution Duration",
    )
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="var(--text-main)",
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No lineage data available for timeline rendering.")

st.markdown(
    "<div class='h3-title' style='margin-top: 24px;'>Historical CPU & Memory Utilization</div>",
    unsafe_allow_html=True,
)
if isinstance(metrics_list, list) and metrics_list:
    df_metrics = pd.DataFrame(metrics_list)
    if "timestamp" in df_metrics.columns:
        df_metrics["timestamp"] = pd.to_datetime(df_metrics["timestamp"])

        col_charts1, col_charts2 = st.columns(2)
        with col_charts1:
            st.markdown(
                "<div class='caption-text'>CPU Trend (%)</div>", unsafe_allow_html=True
            )
            st.line_chart(
                df_metrics.set_index("timestamp")["cpu_percent"], color="#0ea5e9"
            )
        with col_charts2:
            st.markdown(
                "<div class='caption-text'>Memory Trend (MB)</div>",
                unsafe_allow_html=True,
            )
            st.line_chart(
                df_metrics.set_index("timestamp")["peak_memory_mb"], color="#16a34a"
            )
