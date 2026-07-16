import streamlit as st
from pathlib import Path
from dashboard.components.sidebar import render_sidebar


def set_page_config(title: str = "ETL Workspace") -> None:
    """Must be the first Streamlit command in every page."""
    st.set_page_config(
        page_title=title,
        page_icon="🧊",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def render_global_header(current_page: str = "Overview") -> None:
    """Renders the workspace global header with breadcrumbs and deployment metadata."""
    header_html = f"""
    <div class="global-header">
        <div class="header-top">
            <div class="breadcrumbs">
                <span>Workspace</span>
                <span>/</span>
                <span class="current">{current_page}</span>
            </div>
            <div class="environment-badges">
                <span class="badge prod">PROD</span>
                <span class="badge">Pipeline v2.1.4</span>
                <span class="badge">Commit c6d812e</span>
                <span class="badge">Release v2.0.0</span>
                <span class="badge">Scheduler: Manual</span>
            </div>
        </div>
        <div>
            <div class="h1-title" style="margin-bottom: 4px !important;">Grant Proposal ETL Workspace</div>
            <div class="caption-text">End-to-End ETL Pipeline for Government Grant Proposal Data</div>
        </div>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)


def apply_global_layout(current_page: str = "Overview") -> None:
    """Injects global CSS and renders sidebar."""
    css_file = Path(__file__).resolve().parent.parent / "assets" / "style.css"
    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Hide default streamlit padding at the top since we use a custom header
    # Also hide the default Streamlit sidebar navigation
    st.markdown(
        """
        <style>
               .block-container {
                    padding-top: 3rem;
                    padding-bottom: 2rem;
                }
                [data-testid="stSidebarNav"] {
                    display: none;
                }
        </style>
        """,
        unsafe_allow_html=True,
    )

    render_sidebar()
    render_global_header(current_page)
