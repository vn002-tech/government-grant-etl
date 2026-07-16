"""
PostgreSQL database interactions using SQLAlchemy.
"""

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

from src.config.settings import settings
from src.core.exceptions import DatabaseError
from src.core.logger import get_logger
from src.database.connection import get_engine

logger = get_logger(__name__)


class PostgresDB:
    def __init__(self):
        self.engine = get_engine()

    def load_dataframe(
        self, df: pd.DataFrame, table_name: str, if_exists: str = "append"
    ):
        """
        Loads a pandas DataFrame into PostgreSQL safely using transactions.
        """
        logger.info(f"Loading {len(df)} rows into table '{table_name}'")

        try:
            with self.engine.begin() as connection:
                df.to_sql(
                    name=table_name,
                    con=connection,
                    if_exists=if_exists,
                    index=False,
                    method="multi",
                    chunksize=1000,
                )
            logger.info(f"Successfully loaded data into '{table_name}'")
        except SQLAlchemyError as e:
            logger.error(
                f"Failed to load data into '{table_name}'. Transaction rolled back."
            )
            raise DatabaseError(f"Database insertion failed: {e}")
