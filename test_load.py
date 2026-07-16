import sys

sys.path.insert(0, ".")
import pandas as pd
from pathlib import Path

raw_path = Path("data/raw/USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx")
try:
    df = pd.read_excel(raw_path, sheet_name=0, header=2)
    df.columns = [str(c).replace("\n", " ").strip() for c in df.columns]
    df.dropna(how="all", inplace=True)
    df.dropna(how="all", axis=1, inplace=True)
    df.reset_index(drop=True, inplace=True)
    keywords = [
        "NIK",
        "HP",
        "PHONE",
        "TELEPON",
        "EMAIL",
        "REKENING",
        "IJIN",
        "RAB",
        "USULAN",
        "KET",
    ]
    for col in df.columns:
        if any(kw in str(col).upper() for kw in keywords):
            df[col] = df[col].apply(
                lambda x: (
                    f"{str(x).strip()[0]}***{str(x).strip()[-1]}"
                    if pd.notna(x) and len(str(x).strip()) > 2
                    else "***"
                    if pd.notna(x)
                    else x
                )
            )
    print("SUCCESS: ", len(df))
except Exception:
    import traceback

    traceback.print_exc()
