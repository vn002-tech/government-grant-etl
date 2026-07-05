"""
Modular Validation Engine.
"""
import pandas as pd
from typing import List
from src.core.logger import get_logger
from src.core.exceptions import ValidationError

logger = get_logger(__name__)

class BaseValidator:
    def validate(self, df: pd.DataFrame) -> bool:
        raise NotImplementedError

class ValidatorEngine:
    def __init__(self, validators: List[BaseValidator]):
        self.validators = validators

    def run(self, df: pd.DataFrame) -> bool:
        logger.info("Running validation engine...")
        for validator in self.validators:
            if not validator.validate(df):
                return False
        logger.info("Validation passed successfully.")
        return True
