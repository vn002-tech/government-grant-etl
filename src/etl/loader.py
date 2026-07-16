"""
Loader module orchestrates header detection, metadata extraction, and dataframe building.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Tuple

import pandas as pd

from src.config.settings import settings
from src.core.exceptions import HeaderDetectionError
from src.core.logger import get_logger
from src.core.schemas import DatasetMetadata

logger = get_logger(__name__)


class HeaderDetector:
    def __init__(self, file_path: str, sheet_name: str):
        self.file_path = file_path
        self.sheet_name = sheet_name
        self.keywords = [
            "no",
            "nama",
            "alamat",
            "kecamatan",
            "kabupaten",
            "desa",
            "nominal",
            "kegunaan",
            "proposal",
        ]

    def detect(self, df_raw: pd.DataFrame) -> int:
        """
        Detects the header row index by scoring rows based on keywords and non-null values.
        """
        best_score = -1
        header_idx = -1

        # Scan first 20 rows
        for idx, row in df_raw.head(20).iterrows():
            # Convert row to strings and lowercase
            row_strs = [str(x).lower().strip() for x in row if pd.notna(x)]

            # Score: +1 for each non-null value, +2 for each keyword match
            score = len(row_strs)
            for val in row_strs:
                if any(kw in val for kw in self.keywords):
                    score += 2

            if score > best_score and score > 2:  # At least a reasonable score
                best_score = score
                header_idx = idx

        if header_idx == -1:
            raise HeaderDetectionError(
                f"Could not detect header row in sheet {self.sheet_name}"
            )

        logger.info(
            f"Detected header at row {header_idx} for sheet '{self.sheet_name}' (Score: {best_score})"
        )
        return header_idx


class MetadataExtractor:
    def __init__(self):
        self.metadata_dir = settings.METADATA_DIR
        self.metadata_dir.mkdir(parents=True, exist_ok=True)

    def extract_and_save(
        self, file_path: str, sheet_name: str, header_idx: int, df: pd.DataFrame
    ) -> DatasetMetadata:
        """
        Extracts metadata from the dataframe and saves it to a JSON file.
        """
        metadata = DatasetMetadata(
            sheet_name=sheet_name,
            header_row_index=header_idx,
            column_count=len(df.columns),
            row_count=len(df),
            import_date=datetime.now(),
            version="1.0",
        )

        # Save to JSON
        metadata_dict = {
            "sheet_name": metadata.sheet_name,
            "header_row_index": metadata.header_row_index,
            "column_count": metadata.column_count,
            "row_count": metadata.row_count,
            "import_date": metadata.import_date.isoformat(),
            "version": metadata.version,
            "columns": df.columns.tolist(),
        }

        safe_sheet_name = "".join([c if c.isalnum() else "_" for c in sheet_name])
        file_name = Path(file_path).stem
        json_path = self.metadata_dir / f"{file_name}_{safe_sheet_name}_metadata.json"

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(metadata_dict, f, indent=4)

        logger.info(f"Metadata saved to {json_path}")
        return metadata


class ExcelLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.metadata_extractor = MetadataExtractor()

    def load_sheet(self, sheet_name: str) -> Tuple[pd.DataFrame, DatasetMetadata]:
        """
        Loads a single sheet, detects headers, extracts metadata, and returns the cleaned DataFrame.
        """
        logger.info(f"Loading sheet '{sheet_name}' from {self.file_path}")

        # Read raw to detect header
        df_raw = pd.read_excel(
            self.file_path, sheet_name=sheet_name, header=None, nrows=50
        )

        detector = HeaderDetector(self.file_path, sheet_name)
        header_idx = detector.detect(df_raw)

        # Read actual data using detected header
        df = pd.read_excel(self.file_path, sheet_name=sheet_name, header=header_idx)

        # Clean column names (remove newlines, extra spaces)
        df.columns = [str(c).replace("\n", " ").strip() for c in df.columns]

        # Drop fully empty rows and columns
        df.dropna(how="all", inplace=True)
        df.dropna(how="all", axis=1, inplace=True)
        df.reset_index(drop=True, inplace=True)

        # Extract metadata
        metadata = self.metadata_extractor.extract_and_save(
            self.file_path, sheet_name, header_idx, df
        )

        return df, metadata

    def load_all(self) -> Dict[str, pd.DataFrame]:
        """
        Loads all sheets in the Excel workbook.
        """
        xl = pd.ExcelFile(self.file_path)
        dataframes = {}
        for sheet in xl.sheet_names:
            try:
                df, _ = self.load_sheet(sheet)
                dataframes[sheet] = df
            except Exception as e:
                logger.error(f"Failed to load sheet '{sheet}': {e}")
        return dataframes
