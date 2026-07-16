"""
Modular Validation Engine.
"""

from typing import List

import pandas as pd

from src.core.exceptions import ValidationError
from src.core.logger import get_logger

__all__ = ["ValidatorEngine", "ValidationError"]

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
