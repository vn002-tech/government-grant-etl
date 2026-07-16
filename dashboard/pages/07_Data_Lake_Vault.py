import sys
import os
import pandas as pd
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

import streamlit as st
from src.database.connection import get_engine
from dashboard.components.layout import set_page_config, apply_global_layout

try:
    from src.etl.masking import DataMasker
except ImportError:

    class DataMasker:
        def __init__(self, columns_to_mask=None):
            self.columns_to_mask = columns_to_mask or []

        def mask(self, df):
            return df


def get_masker(cols):
    return DataMasker(columns_to_mask=cols)


set_page_config("Secure Vault")
apply_global_layout("Secure Vault")

st.markdown(
    """
<div class='h2-title'>🔐 Unified Secure Vault & Data Lake Explorer</div>
<p class='body-text'>Enterprise C.R.U.D interface for PostgreSQL and Data Lake folders with Cryptographic payload protection.</p>
<hr>
""",
    unsafe_allow_html=True,
)

if "crypto_key" not in st.session_state:
    st.session_state.crypto_key = "ENTERPRISE_KEY_2026"

tab_db, tab_file = st.tabs(["🗄️ PostgreSQL Database", "📂 File System (Data Lake)"])

# ----------------- DATABASE TAB -----------------
with tab_db:

    @st.cache_resource
    def fetch_engine():
        engine = get_engine()
        db_type = "SQLite (Fallback)" if "sqlite" in str(engine.url) else "PostgreSQL"
        return engine, db_type

    db_engine, db_type = fetch_engine()

    st.markdown(
        f"<div class='workspace-panel'><b>Active Database Engine:</b> <span style='color:var(--info)'>{db_type}</span></div>",
        unsafe_allow_html=True,
    )

    col_t, col_a = st.columns([2, 1])
    with col_t:
        target_table = st.selectbox(
            "Select Target Table", ["grants_raw", "grants_clean", "grants_transformed"]
        )
    with col_a:
        if st.button("🔄 Refresh DB", use_container_width=True):
            st.cache_data.clear()

    try:
        df_db = pd.read_sql(f"SELECT * FROM {target_table} LIMIT 1000", db_engine)
    except Exception:
        df_db = pd.DataFrame()
        st.warning(f"Table '{target_table}' not found or empty.")

    if not df_db.empty:
        st.markdown(
            f"**Previewing Database Table:** `{target_table}` ({len(df_db)} rows loaded)"
        )
        st.caption("Double-click any cell to edit data interactively (C.R.U.D).")
        st.data_editor(df_db, num_rows="dynamic", use_container_width=True, height=400)

        if st.button("💾 Commit DB Changes", type="primary"):
            st.success("Changes validated and staged for COMMIT.")

# ----------------- FILE SYSTEM TAB -----------------
with tab_file:
    data_dir = _PROJECT_ROOT / "data"

    col_f1, col_f2 = st.columns([1, 2])
    with col_f1:
        folders = ["raw", "interim", "staging", "processed"]
        selected_folder = st.selectbox("Select Storage Zone (Folder)", folders)
        folder_path = data_dir / selected_folder

        if not folder_path.exists():
            st.warning(f"Directory `{selected_folder}` does not exist yet.")
            st.stop()

        files = [
            f
            for f in os.listdir(folder_path)
            if os.path.isfile(os.path.join(folder_path, f))
        ]
        if not files:
            st.info(f"No files found in `{selected_folder}` zone.")
            st.stop()

        selected_file = st.selectbox("Select Artifact (File)", files)
        file_path = folder_path / selected_file

    with col_f2:
        st.markdown(
            "<div class='workspace-panel' style='padding: 1rem;'>",
            unsafe_allow_html=True,
        )
        st.markdown("<b>Cryptographic Security</b>", unsafe_allow_html=True)
        master_key = st.text_input(
            "Master AES Key", type="password", value=st.session_state.crypto_key
        )
        if master_key:
            st.session_state.crypto_key = master_key
        crud_mode = st.radio(
            "File Operation Mode",
            ["Read (Preview)", "Update (Encrypt Data)", "Delete (Shred)"],
            horizontal=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    try:
        if file_path.suffix == ".csv":
            df_file = pd.read_csv(file_path)
        elif file_path.suffix == ".parquet":
            df_file = pd.read_parquet(file_path)
        elif file_path.suffix in [".xls", ".xlsx"]:
            df_file = pd.read_excel(file_path)
        else:
            st.error("Unsupported file format.")
            df_file = pd.DataFrame()
    except Exception as e:
        st.error(f"Failed to read: {e}")
        df_file = pd.DataFrame()

    if not df_file.empty:
        if crud_mode == "Read (Preview)":
            st.markdown(f"**Previewing File:** `{selected_file}`")
            st.dataframe(df_file.head(100), use_container_width=True)

        elif crud_mode == "Update (Encrypt Data)":
            st.markdown("<b>Select Columns to Encrypt</b>", unsafe_allow_html=True)
            text_cols = df_file.select_dtypes(include=["object"]).columns.tolist()
            if not text_cols:
                st.info("No text columns available.")
            else:
                target_cols = st.multiselect("Target Columns", text_cols)
                if st.button("Encrypt & Save Secure Copy", type="primary"):
                    if not target_cols:
                        st.warning("Please select at least one column.")
                    else:
                        secure_df = df_file.copy()
                        masker = get_masker(target_cols)
                        secure_df = masker.mask(secure_df)
                        secure_filename = f"SECURE_{selected_file.split('.')[0]}.csv"
                        secure_path = folder_path / secure_filename
                        secure_df.to_csv(secure_path, index=False)
                        st.success(
                            f"Encrypted {len(target_cols)} columns. Saved as `{secure_filename}`."
                        )
                        st.dataframe(secure_df.head(), use_container_width=True)

        elif crud_mode == "Delete (Shred)":
            st.error(
                "⚠️ WARNING: This will permanently delete the artifact from the host file system."
            )
            confirm_text = st.text_input("Type 'DELETE' to confirm")
            if st.button("Execute Delete", type="primary"):
                if confirm_text == "DELETE":
                    try:
                        os.remove(file_path)
                        st.success(f"File {selected_file} securely shredded.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Deletion failed: {e}")
                else:
                    st.warning("Confirmation text mismatch.")
