import streamlit as st
from typing import Optional


def render_metric_card(
    label: str,
    value: str,
    sub_label: Optional[str] = None,
    color: str = "var(--text-main)",
) -> None:
    """Renders a minimalist enterprise metric card."""
    sub_html = f'<div class="metric-sub">{sub_label}</div>' if sub_label else ""
    st.markdown(
        f"""
        <div class="enterprise-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="color: {color};">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )
