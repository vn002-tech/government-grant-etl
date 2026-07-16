"""
Aggregations and feature engineering module.
"""

import pandas as pd

from src.core.logger import get_logger

logger = get_logger(__name__)


class DataTransformer:
    def __init__(self):
        pass

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Starting data transformation.")

        # Ensure standard columns exist, provide fallbacks if necessary
        df = self._add_derived_features(df)

        # Additional transformations like handling specific date formats
        df = self._standardize_dates(df)

        logger.info("Data transformation completed.")
        return df

    def _add_derived_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Adds business-specific derived features."""
        if "city" in df.columns and "district" in df.columns:
            # Create a full region code or name for dashboard aggregations
            df["full_region"] = (
                df["city"].astype(str) + " - " + df["district"].astype(str)
            )
        return df

    def _standardize_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        if "proposal_date" in df.columns:
            # Attempt to parse mixed date formats (e.g., '12 Februari 2025' or '2025-04-24')
            # For simplicity, we just use pd.to_datetime with a custom function if needed.
            # Indonesian month mapping could go here for production.
            pass
        return df
