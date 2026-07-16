import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

# 1. Title
cells.append(nbf.v4.new_markdown_cell("# Notebook 05: Data Mapping"))

# 2. Objective
cells.append(
    nbf.v4.new_markdown_cell(
        "## 1. Objective\nThe objective of this notebook is to execute the Data Mapping phase. We will standardize local Indonesian column names into universal, lower-snake_case English schemas to match the target Data Warehouse (PostgreSQL) specification."
    )
)

# 3. Background
cells.append(
    nbf.v4.new_markdown_cell(
        "## 2. Background\nRaw Excel files generally contain headers that are human-readable but not machine-friendly (e.g., 'NO HP KEPALA', 'NAMA LEMBAGA'). Standardising these headers into a strict schema (e.g., 'head_phone', 'institution_name') avoids SQL syntax errors and ensures seamless integration with modern BI tools."
    )
)

# 4. Input Dataset
cells.append(
    nbf.v4.new_markdown_cell(
        "## 3. Input Dataset\n- **Source**: Masked DataFrame from Notebook 04.\n- **Dependencies**: Uses `DataMapper` from `src.etl.mapping`."
    )
)

# 5. Dependencies
cells.append(nbf.v4.new_markdown_cell("## 4. Dependencies"))
cells.append(
    nbf.v4.new_code_cell(
        "import sys\nimport pandas as pd\nfrom pathlib import Path\nimport matplotlib.pyplot as plt\n\n# Configure project root\nproject_root = Path('.').resolve().parent\nsys.path.insert(0, str(project_root))\n\n# Import enterprise modules\nfrom src.etl.loader import ExcelLoader\nfrom src.etl.cleaning import DataCleaner\nfrom src.etl.masking import DataMasker\nfrom src.etl.mapping import DataMapper"
    )
)

# 6. Workflow Diagram
cells.append(
    nbf.v4.new_markdown_cell(
        "## 5. Workflow Diagram\n```mermaid\ngraph TD;\n    A[Masked DataFrame] --> B(DataMapper);\n    B --> C{Mapping Dictionary};\n    C -->|Match| D[English snake_case];\n    C -->|No Match| E[Lowercase & Replace Space];\n    D --> F[Mapped DataFrame];\n    E --> F;\n```"
    )
)

# 7. Implementation
cells.append(nbf.v4.new_markdown_cell("## 6. Implementation"))

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.1 Setup Previous Stages\nLoading, cleaning, and masking data sequentially to arrive at the input state for mapping."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        "file_path = project_root / 'data' / 'raw' / 'USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx'\nloader = ExcelLoader(str(file_path))\ndf, _ = loader.load_sheet('LP KEAGAMAAN')\n\ncleaner = DataCleaner()\ndf_clean = cleaner.clean(df)\n\nmasker = DataMasker()\ndf_masked = masker.mask(df_clean)\n\nprint(\"Upstream processing complete. Raw Columns:\")\nprint(list(df_masked.columns))"
    )
)

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.2 Mapping Dictionary Reference\nReviewing the core dictionary inside our configuration. If a column isn't found in the explicit dictionary, the engine defaults to a fallback formatting logic (`.str.lower().replace(' ', '_')`)."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        "mapper = DataMapper()\n# Display a subset of the internal mapping dictionary to demonstrate configuration\nmapping_subset = {k: mapper.standard_columns[k] for k in list(mapper.standard_columns.keys())[:5]}\nprint(\"Internal Mapping Dictionary (Sample):\")\ndisplay(pd.DataFrame(list(mapping_subset.items()), columns=['Raw Header', 'Target Schema']))"
    )
)

cells.append(
    nbf.v4.new_markdown_cell(
        "### 6.3 Column Mapping Execution\nApplying the column mapping across the entire dataset."
    )
)
cells.append(
    nbf.v4.new_code_cell(
        'df_mapped = mapper.map_columns(df_masked.copy())\n\nprint("\\nMAPPED COLUMNS:")\nprint(list(df_mapped.columns))\n\nprint("\\nDATA PREVIEW (First 5 Rows):")\ndisplay(df_mapped.head())'
    )
)

# 8. Output
cells.append(
    nbf.v4.new_markdown_cell(
        "## 7. Output\n- Output is `df_mapped`, a structured pandas DataFrame fully compliant with PostgreSQL standard table designs (no spaces, no capital letters, standardized English equivalents)."
    )
)

# 9. Interpretation
cells.append(
    nbf.v4.new_markdown_cell(
        "## 8. Interpretation\n- **Schema Standardization**: Columns like `NAMA LEMBAGA` successfully mutated to `institution_name`. This eliminates the need for alias queries (`AS`) in downstream SQL logic.\n- **Fallback Logic**: Any unknown columns provided by users dynamically fallback to a safe format, ensuring the pipeline does not break if a department adds an unexpected column.\n- **Data Fidelity**: The actual row data remains untouched. This step is purely architectural."
    )
)

# 10. Conclusion
cells.append(
    nbf.v4.new_markdown_cell(
        "## 9. Conclusion\nThe Data Mapping phase proves that our ETL is highly adaptable. It decouples the human-centric Excel interface from the strict database tier. The schema is now robust enough to accept feature engineering."
    )
)

# 11. Next Notebook
cells.append(
    nbf.v4.new_markdown_cell(
        "## 10. Next Step\nProceed to **`06_data_transformation.ipynb`** to perform explicit type casting, generate derived columns (e.g., regional concatenations), and prepare the final unified dataset for loading."
    )
)

nb["cells"] = cells

with open("notebooks/05_data_mapping.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Notebook 05 generated.")
