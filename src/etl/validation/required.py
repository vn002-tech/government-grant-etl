"""
Required Columns Validation.
"""
import pandas as pd
from typing import List
from src.core.logger import get_logger
from src.etl.validation import BaseValidator

logger = get_logger(__name__)

class RequiredColumnsValidator(BaseValidator):
    def __init__(self, required_columns: List[str]):
        self.required_columns = [col.upper() for col in required_columns]

    def validate(self, df: pd.DataFrame) -> bool:
        df_cols = [str(col).upper() for col in df.columns]
        missing = [col for col in self.required_columns if col not in df_cols]
        
        if missing:
            logger.error(f"Validation Failed: Missing required columns: {missing}")
            return False
            
        logger.info("RequiredColumnsValidator: Passed")
        return True
