import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
from dashboard.components.layout import set_page_config, apply_global_layout

set_page_config("Grant Proposal ETL Workspace")
apply_global_layout("Overview")

st.markdown(
    "<div style='font-size: 16px; margin-top: 24px; color: var(--text-muted);'>Please select an operational view from the Workspace sidebar to begin.</div>",
    unsafe_allow_html=True,
)
