import sys
from pathlib import Path
from datetime import datetime

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
from dashboard.components.layout import set_page_config, apply_global_layout
from dashboard.services.benchmark_reader import load_benchmark
from dashboard.services.lineage_reader import load_lineage

set_page_config("Workspace Overview")
apply_global_layout("Overview")

# Load real artifacts
bench_metrics = load_benchmark()
latest_bench = (
    bench_metrics[-1] if isinstance(bench_metrics, list) and bench_metrics else {}
)

lineage_data = load_lineage()
# Extract lineage metadata for overview
total_input_rows = 0
total_output_rows = 0
total_removed = 0
activity_logs = []

for filename, data in lineage_data.items():
    stage = data.get("stage", "")
    ts = data.get("timestamp", "")

    if "clean" in stage:
        total_input_rows += data.get("input_rows", 0)
        total_output_rows += data.get("output_rows", 0)
        total_removed += data.get("removed_rows", 0)

    try:
        dt = datetime.fromisoformat(ts)
        time_str = dt.strftime("%H:%M:%S")
    except:
        time_str = "00:00:00"

    activity_logs.append(
        {
            "time": time_str,
            "ts": ts,
            "stage": stage.replace("_Sheet1", "").capitalize(),
            "rows": data.get("output_rows", 0),
        }
    )

# Sort activity logs by timestamp descending
activity_logs.sort(key=lambda x: x["ts"], reverse=True)

# Node Graph Rendering
duration = latest_bench.get("execution_time_sec", 0)
status_color = "var(--success)" if duration > 0 else "var(--muted)"
status_icon = "✓" if duration > 0 else "..."

st.markdown(
    "<div class='h2-title'>Pipeline Execution Flow</div>", unsafe_allow_html=True
)
pipeline_nodes_html = f"""
<div class="workspace-panel">
    <div class="pipeline-graph">
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px;">📄</span>
            <div class="node-title">Source Excel</div>
            <div class="node-meta">Raw Data</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">📥</span>
            <div class="node-title">Extract</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> OK</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">🔍</span>
            <div class="node-title">Profiling</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> OK</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">🧹</span>
            <div class="node-title">Cleaning</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> {total_output_rows} rows</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">🛡️</span>
            <div class="node-title">Validation</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> {total_removed} rejected</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">🔄</span>
            <div class="node-title">Transform</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> Mapped</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">🗄️</span>
            <div class="node-title">PostgreSQL</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> Loaded</div>
        </div>
        <div class="pipeline-connector">────►</div>
        <div class="pipeline-node">
            <span style="font-size: 16px; margin-bottom: 4px; color: {status_color};">📦</span>
            <div class="node-title">Parquet</div>
            <div class="node-meta"><span style="color: {status_color};">{status_icon}</span> Exported</div>
        </div>
    </div>
</div>
"""
st.markdown(pipeline_nodes_html, unsafe_allow_html=True)

# 30/70 Asymmetrical Split for Workspace Data
col_left, col_right = st.columns([1, 2.5], gap="large")

with col_left:
    st.markdown(
        "<div class='h3-title'>Technical Metadata</div>", unsafe_allow_html=True
    )

    run_id = (
        f"run_{latest_bench.get('timestamp', 'unknown')[:10].replace('-', '')}"
        if "timestamp" in latest_bench
        else "N/A"
    )

    st.markdown(
        f"""
    <div class="workspace-panel" style="font-size: 12px;">
        <div style="display: flex; flex-direction: column; gap: 8px;">
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Run ID</span>
                <span style="font-family: monospace; color: var(--primary);">{run_id}</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Execution Engine</span>
                <span style="font-family: monospace; color: var(--primary);">Python ETL</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Storage Target</span>
                <span style="font-family: monospace; color: var(--primary);">PostgreSQL 16</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Export Format</span>
                <span style="font-family: monospace; color: var(--primary);">Parquet (Snappy)</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Host OS CPU Peak</span>
                <span style="font-family: monospace; color: var(--primary);">{latest_bench.get("cpu_percent", 0)}%</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: var(--text-muted);">Host OS RAM Peak</span>
                <span style="font-family: monospace; color: var(--primary);">{latest_bench.get("peak_memory_mb", 0)} MB</span>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col_right:
    # Top metrics inside the right column
    st.markdown("<div class='h3-title'>Execution Summary</div>", unsafe_allow_html=True)
    st.markdown(
        f"""
    <div style="display: flex; gap: 16px; margin-bottom: 16px;">
        <div class="workspace-panel" style="flex: 1; margin-bottom: 0;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Rows Processed</div>
            <div style="font-size: 24px; font-weight: 600;">{total_output_rows}</div>
        </div>
        <div class="workspace-panel" style="flex: 1; margin-bottom: 0;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Rows Rejected</div>
            <div style="font-size: 24px; font-weight: 600; color: var(--danger);">{total_removed}</div>
        </div>
        <div class="workspace-panel" style="flex: 1; margin-bottom: 0;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Total Runtime</div>
            <div style="font-size: 24px; font-weight: 600;">{latest_bench.get("execution_time_sec", 0):.2f}s</div>
        </div>
        <div class="workspace-panel" style="flex: 1; margin-bottom: 0;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Rows / Sec</div>
            <div style="font-size: 24px; font-weight: 600;">{latest_bench.get("rows_per_sec", 0):.1f}</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div class='h3-title' style='margin-top: 24px;'>Activity Feed (Lineage Metadata)</div>",
        unsafe_allow_html=True,
    )

    feed_html = '<div class="workspace-panel"><div class="activity-feed">'
    if not activity_logs:
        feed_html += "<div>No recent activity logs found.</div>"
    else:
        for idx, act in enumerate(activity_logs[:5]):
            feed_html += f"""
            <div class="activity-item">
                <div class="activity-time">{act["time"]}</div>
                <div>
                    <div class="activity-content"><strong>{act["stage"]} Phase Completed</strong></div>
                    <div class="activity-meta">Processed {act["rows"]} records successfully.</div>
                </div>
            </div>
            """
            if idx < 4 and idx < len(activity_logs) - 1:
                feed_html += '<div style="border-left: 2px solid var(--border); margin-left: 20px; height: 16px;"></div>'

    feed_html += "</div></div>"
    st.markdown(feed_html, unsafe_allow_html=True)
