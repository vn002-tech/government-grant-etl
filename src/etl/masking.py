"""
Data Masking Module.
"""

from typing import List

import pandas as pd
from cryptography.fernet import Fernet

from src.core.logger import get_logger

logger = get_logger(__name__)


class DataMasker:
    def __init__(self, columns_to_mask: List[str] | None = None):
        if columns_to_mask is None:
            # Explicitly target user requested columns
            columns_to_mask = [
                "NO HP KEPALA",
                "NO IJIN OPERASIONAL",
                "RAB",
                "USULAN",
                "KETERANGAN",
                "KET",
            ]
        self.columns_to_mask = [c.upper() for c in columns_to_mask]

        # In a real enterprise system, load this from AWS Secrets Manager or .env
        self._key = Fernet.generate_key()
        self.cipher = Fernet(self._key)

        # Auto detect keywords
        self.auto_detect_keywords = [
            "NIK",
            "HP",
            "PHONE",
            "TELEPON",
            "EMAIL",
            "REKENING",
        ]

    def mask(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Starting cryptographic data masking process.")

        df_cols = {str(col).upper(): col for col in df.columns}

        targets = set()
        for upper_col, actual_col in df_cols.items():
            if upper_col in self.columns_to_mask:
                targets.add(actual_col)
            elif any(kw in upper_col for kw in self.auto_detect_keywords):
                targets.add(actual_col)

        for col in targets:
            logger.info(f"Encrypting column: {col}")
            df[col] = df[col].apply(self._encrypt_value)

        return df

    def _encrypt_value(self, val):
        if pd.isna(val) or val == "":
            return val
        val_str = str(val).strip()
        # Encrypt the string and return as a string (decode from bytes)
        return self.cipher.encrypt(val_str.encode("utf-8")).decode("utf-8")
