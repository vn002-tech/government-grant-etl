"""
Datatype Validation.
"""

from typing import Dict

import pandas as pd

from src.core.logger import get_logger
from src.etl.validation import BaseValidator

logger = get_logger(__name__)


class DatatypeValidator(BaseValidator):
    def __init__(self, type_mapping: Dict[str, str]):
        self.type_mapping = {k.upper(): v for k, v in type_mapping.items()}

    def validate(self, df: pd.DataFrame) -> bool:
        df_cols = {str(col).upper(): col for col in df.columns}

        for col, expected_type in self.type_mapping.items():
            if col in df_cols:
                actual_col = df_cols[col]
                # Try a quick conversion check or just log
                try:
                    if expected_type == "numeric":
                        pd.to_numeric(df[actual_col], errors="raise")
                    elif expected_type == "datetime":
                        pd.to_datetime(df[actual_col], errors="raise")
                except ValueError as e:
                    logger.error(
                        f"DatatypeValidator: Column '{actual_col}' failed {expected_type} conversion: {e}"
                    )
                    return False

        logger.info("DatatypeValidator: Passed")
        return True
