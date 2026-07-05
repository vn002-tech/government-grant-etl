"""
Data cleaning and normalization module.
"""
import pandas as pd
from typing import List
from src.core.logger import get_logger

logger = get_logger(__name__)

class DataCleaner:
    def __init__(self):
        pass

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Executes standard data cleaning steps.
        """
        logger.info(f"Starting data cleaning on dataframe shape {df.shape}")
        
        # 1. Strip whitespace from string columns
        df = self._strip_whitespace(df)
        
        # 2. Normalize text to uppercase (useful for standardizing names/addresses)
        df = self._normalize_text(df)
        
        # 3. Clean numeric columns (optional depending on specific mapping)
        # We will handle specific datatypes in transformation, but basic string cleanup is done here
        
        logger.info(f"Finished data cleaning. Current shape {df.shape}")
        return df

    def _strip_whitespace(self, df: pd.DataFrame) -> pd.DataFrame:
        for col in df.select_dtypes(include=['object']):
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
            # Remove double spaces
            df[col] = df[col].apply(lambda x: " ".join(x.split()) if isinstance(x, str) else x)
        return df

    def _normalize_text(self, df: pd.DataFrame) -> pd.DataFrame:
        for col in df.select_dtypes(include=['object']):
            df[col] = df[col].apply(lambda x: x.upper() if isinstance(x, str) else x)
        return df
