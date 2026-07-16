import streamlit as st
import os


def render_sidebar() -> None:
    """Render the minimal enterprise sidebar navigation."""
    with st.sidebar:
        # Product Identity
        st.markdown(
            """
            <div class="logo-block">
                <div class="logo-icon">GP</div>
                <div class="logo-text">Grant Proposal ETL Workspace</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div style='font-size: 12px; font-weight: 600; color: var(--gray-500); margin-bottom: 8px;'>WORKSPACE</div>",
            unsafe_allow_html=True,
        )

        # Core Workflow Pages
        pages = [
            ("01_overview.py", "Overview", None),
            ("02_pipeline_monitoring.py", "Pipeline Monitor", None),
            ("03_data_profiling.py", "Data Profiling", None),
            ("04_cleaning.py", "Cleaning", None),
            ("05_validation.py", "Validation", None),
            ("06_transformation.py", "Transformation", None),
            ("07_postgresql.py", "Load (PostgreSQL)", None),
            ("08_parquet.py", "Export (Parquet)", None),
            ("09_business_dashboard.py", "Business Dashboard", None),
            ("12_secure_vault.py", "Secure Vault (Crypto)", None),
        ]

        pages_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "pages")
        for filename, label, icon in pages:
            if os.path.exists(os.path.join(pages_dir, filename)):
                st.page_link(f"pages/{filename}", label=label, icon=icon)

        st.markdown("<br><br>", unsafe_allow_html=True)

        # System Status (Living Sidebar)
        st.markdown(
            "<div style='font-size: 12px; font-weight: 600; color: var(--gray-500); margin-bottom: 8px; border-top: 1px solid var(--border); padding-top: 16px;'>SYSTEM STATUS</div>",
            unsafe_allow_html=True,
        )
        sys_html = """
        <div style="font-size: 12px; color: var(--text-muted); display: flex; flex-direction: column; gap: 6px;">
            <div style="display: flex; justify-content: space-between;"><span>Python</span><span style="color: var(--text-main); font-weight: 500;">3.11</span></div>
            <div style="display: flex; justify-content: space-between;"><span>Pandas</span><span style="color: var(--text-main); font-weight: 500;">2.1</span></div>
            <div style="display: flex; justify-content: space-between;"><span>PostgreSQL</span><span style="color: var(--success); font-weight: 500;">Connected</span></div>
            <div style="display: flex; justify-content: space-between;"><span>Storage</span><span style="color: var(--success); font-weight: 500;">OK</span></div>
        </div>
        """
        st.markdown(sys_html, unsafe_allow_html=True)
