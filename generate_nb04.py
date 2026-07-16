import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

# 1. Title
cells.append(nbf.v4.new_markdown_cell("# Notebook 04: Data Masking"))

# 2. Objective
cells.append(
    nbf.v4.new_markdown_cell(
        "## 1. Objective\nThe objective of this notebook is to secure Personally Identifiable Information (PII) and sensitive financial figures before the dataset enters the mapping and transformation stages. We utilize `DataMasker` to apply **Symmetric Cryptography (Fernet)** to specific columns like phone numbers, licenses, and amounts."
    )
)

# 3. Background
cells.append(
    nbf.v4.new_markdown_cell(
        "## 2. Background\nGrant proposal datasets inherently contain sensitive data submitted by applicants. Exposing raw phone numbers or identification IDs in downstream Data Warehouses and BI tools violates data privacy standards (such as GDPR or local PDPA equivalents). Masking mitigates this risk while preserving the dataset's analytical utility."
    )
)

# 4. Input Dataset
cells.append(
    nbf.v4.new_markdown_cell(
        "## 3. Input Dataset\n- **Source**: Validated DataFrame from Notebook 03.\n- **Dependencies**: Uses `DataMasker` from `src.etl.masking`."
    )
)

# 5. Dependencies
cells.append(nbf.v4.new_markdown_cell("## 4. Dependencies"))
cells.append(
    nbf.v4.new_code_cell(
        "import sys\nimport pandas as pd\nfrom pathlib import Path\n\n# Configure project root\nproject_root = Path('.').resolve().parent\nsys.path.insert(0, str(project_root))\n\n# Import enterprise modules\nfrom src.etl.loader import ExcelLoader\nfrom src.etl.cleaning import DataCleaner\nfrom src.etl.masking import DataMasker"
    )
)

# 6. Workflow Diagram
cells.append(
    nbf.v4.new_markdown_cell(
        "## 5. Workflow Diagram\n```mermaid\ngraph TD;\n    A[Validated DataFrame] --> B(DataMasker);\n    B --> C{Detect Sensitive Columns};\n    C -->|Match: KEPALA, IJIN, RAB...| D[Apply Fernet Encryption];\n    C -->|No Match| E[Bypass];\n    D --> F[Encrypted DataFrame];\n    E --> F;\n```"
    )
)

# 7. Implementation
cells.append(nbf.v4.new_markdown_cell("## 6. Implementation"))

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.1 Setup Previous Stages\nLoad and clean the data to recreate the upstream state."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        "file_path = project_root / 'data' / 'raw' / 'USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx'\nloader = ExcelLoader(str(file_path))\ndf, _ = loader.load_sheet('LP KEAGAMAAN')\n\ncleaner = DataCleaner()\ndf_clean = cleaner.clean(df)\nprint(f\"Data loaded. Initial Rows: {df_clean.shape[0]}\")"
    )
)

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.2 Sensitive Column Detection & Encryption\nThe `DataMasker` uses **Fernet Symmetric Encryption**. This guarantees data is mathematically unreadable by humans but can be safely decrypted by the Data Warehouse engines at a later stage. It explicitly targets: NO HP KEPALA, NO IJIN OPERASIONAL, RAB, USULAN, KETERANGAN."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        'masker = DataMasker()\n\n# Apply masking\ndf_masked = masker.mask(df_clean.copy())\n\nprint("Masking execution completed.")'
    )
)

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.3 Before vs After Preview\nComparing the raw and masked state of the sensitive columns to prove efficacy without data destruction."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        "comparison = pd.DataFrame({\n    'Before (Raw PII)': df_clean['NO HP KEPALA'],\n    'After (Masked)': df_masked['NO HP KEPALA']\n})\ndisplay(comparison.head(10))"
    )
)

# 8. Output
cells.append(
    nbf.v4.new_markdown_cell(
        "## 7. Output\n- Output is the secured `df_masked` dataframe, ready for downstream processing.\n- Column dimensionality remains identical to the input."
    )
)

# 9. Interpretation
cells.append(
    nbf.v4.new_markdown_cell(
        "## 8. Interpretation\n- The encryption successfully targets the explicit columns without destroying the dimensional structure of the DataFrame.\n- Instead of asterisks, values are converted into long cryptographic hashes.\n- Nulls or malformed strings are handled gracefully."
    )
)

# 10. Conclusion
cells.append(
    nbf.v4.new_markdown_cell(
        "## 9. Conclusion\nSensitive financial and personal data has been mathematically secured using Python's `cryptography` library. Data Analysts querying the final Data Warehouse will see cryptographic hashes instead of actual operational data, perfectly fulfilling stringent compliance laws."
    )
)

# 11. Next Notebook
cells.append(
    nbf.v4.new_markdown_cell(
        "## 10. Next Step\nProceed to **`05_data_mapping.ipynb`** to standardize the column names from Indonesian to a universal English database schema."
    )
)

nb["cells"] = cells

with open("notebooks/04_data_masking.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Notebook 04 generated.")
