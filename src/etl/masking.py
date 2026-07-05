"""
Data Masking Module.
"""
import pandas as pd
import re
from typing import List
from src.core.logger import get_logger

logger = get_logger(__name__)

class DataMasker:
    def __init__(self, columns_to_mask: List[str] = None):
        self.columns_to_mask = [c.upper() for c in (columns_to_mask or [])]
        # Common sensitive column keywords
        self.auto_detect_keywords = ['NIK', 'HP', 'PHONE', 'TELEPON', 'EMAIL', 'REKENING']

    def mask(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Starting data masking process.")
        
        df_cols = {str(col).upper(): col for col in df.columns}
        
        # Determine columns to mask
        targets = set()
        for upper_col, actual_col in df_cols.items():
            if upper_col in self.columns_to_mask:
                targets.add(actual_col)
            elif any(kw in upper_col for kw in self.auto_detect_keywords):
                targets.add(actual_col)
                
        for col in targets:
            logger.info(f"Masking column: {col}")
            df[col] = df[col].apply(self._mask_value)
            
        return df

    def _mask_value(self, val):
        if pd.isna(val):
            return val
        val_str = str(val).strip()
        if len(val_str) <= 4:
            return "***"
        # Mask all but the last 4 characters
        return "*" * (len(val_str) - 4) + val_str[-4:]
