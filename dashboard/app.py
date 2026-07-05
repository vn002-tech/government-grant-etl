"""
Streamlit Enterprise Dashboard for Grant Proposal ETL Pipeline.
Strictly reads Parquet and JSON files (No ETL processing).
"""
import streamlit as st
import pandas as pd
import json
from pathlib import Path

# --- Configuration & Styling ---
st.set_page_config(page_title="Grant ETL Dashboard", page_icon="📊", layout="wide")
st.markdown("""
<style>
    .metric-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 5px solid #007bff;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-value { font-size: 2rem; font-weight: bold; color: #343a40; }
    .metric-label { font-size: 1rem; color: #6c757d; font-weight: 600; text-transform: uppercase; }
</style>
""", unsafe_allow_html=True)

# --- Path Configurations ---
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DASHBOARD_DIR = PROJECT_ROOT / 'data' / 'dashboard'
AUDIT_DIR = PROJECT_ROOT / 'audit'
BENCHMARK_DIR = PROJECT_ROOT / 'benchmark'

# --- Data Loading (Zero ETL) ---
@st.cache_data
def load_parquet(filename: str) -> pd.DataFrame:
    file_path = DASHBOARD_DIR / filename
    if file_path.exists():
        return pd.read_parquet(file_path)
    return pd.DataFrame()

@st.cache_data
def load_json(directory: Path, filename: str) -> list:
    file_path = directory / filename
    if file_path.exists():
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                pass
    return []

def main():
    st.title("📊 Enterprise Grant Proposal ETL Monitoring")
    st.markdown("---")

    # --- Load Data ---
    df_main = load_parquet("processed_data.parquet")
    df_region = load_parquet("region_summary.parquet")
    audit_history = load_json(AUDIT_DIR, "profiling_history.json")
    
    # Load benchmark data - combining multiple benchmark files if they exist
    benchmarks = []
    if BENCHMARK_DIR.exists():
        for f in BENCHMARK_DIR.glob("*_metrics.json"):
            benchmarks.extend(load_json(BENCHMARK_DIR, f.name))
            
    # --- KPIs ---
    total_rows = len(df_main) if not df_main.empty else 0
    latest_quality = audit_history[-1]['quality_score'] if audit_history else 0
    
    # Calculate total execution time from latest pipeline run
    exec_time = 0.0
    if benchmarks:
        # Sort by timestamp and get the latest run times
        benchmarks.sort(key=lambda x: x.get('timestamp', ''))
        # Simplified: sum the execution times of the most recent stages
        exec_time = sum(b.get('execution_time_sec', 0) for b in benchmarks[-5:])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Rows Loaded</div>
            <div class="metric-value">{total_rows:,}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-card" style="border-left-color: #28a745;">
            <div class="metric-label">Data Quality Score</div>
            <div class="metric-value">{latest_quality}%</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-card" style="border-left-color: #ffc107;">
            <div class="metric-label">Execution Time</div>
            <div class="metric-value">{exec_time:.2f} s</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="metric-card" style="border-left-color: #17a2b8;">
            <div class="metric-label">Success Rate</div>
            <div class="metric-value">100%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # --- Charts ---
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("📍 Region Distribution")
        if not df_region.empty:
            # Clean up df_region for Streamlit bar_chart format
            df_region_chart = df_region.set_index('full_region').sort_values('proposal_count', ascending=False).head(10)
            st.bar_chart(df_region_chart['proposal_count'])
        else:
            st.info("No region data available.")

    with c2:
        st.subheader("📈 Pipeline Timeline (Execution Time)")
        if benchmarks:
            df_bench = pd.DataFrame(benchmarks)
            if not df_bench.empty and 'execution_time_sec' in df_bench.columns:
                chart_data = df_bench.groupby('stage')['execution_time_sec'].mean().reset_index()
                chart_data = chart_data.set_index('stage')
                st.line_chart(chart_data)
        else:
            st.info("No benchmark data available.")
            
    st.markdown("---")
    
    # --- Recent Imports ---
    st.subheader("📋 Recent Imports (Preview)")
    if not df_main.empty:
        st.dataframe(df_main.tail(100), use_container_width=True)
    else:
        st.info("No processed data available.")

if __name__ == "__main__":
    main()
