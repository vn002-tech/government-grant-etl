"""
Duplicate Rows Validation.
"""

from typing import List, Optional

import pandas as pd

from src.core.logger import get_logger
from src.etl.validation import BaseValidator

logger = get_logger(__name__)


class DuplicateValidator(BaseValidator):
    def __init__(self, subset: Optional[List[str]] = None):
        # subset of columns to check for duplicates (e.g. NAMA LEMBAGA)
        self.subset = [col.upper() for col in subset] if subset else None

    def validate(self, df: pd.DataFrame) -> bool:
        df_cols = [str(col).upper() for col in df.columns]

        check_subset = None
        if self.subset:
            # Map subset to actual columns if they exist
            check_subset = [
                df.columns[df_cols.index(col)] for col in self.subset if col in df_cols
            ]

        duplicates = df.duplicated(subset=check_subset).sum()

        if duplicates > 0:
            logger.warning(
                f"DuplicateValidator: Found {duplicates} duplicate rows based on subset {self.subset}. Depending on business rules, this might require deduplication."
            )
            # We don't fail validation immediately for duplicates, just warn, but can be adjusted based on strictness.
        else:
            logger.info("DuplicateValidator: Passed (No duplicates)")

        return True
