"""
Generates Dashboard datasets in Parquet format.
"""

import pandas as pd

from src.config.settings import settings
from src.core.logger import get_logger

logger = get_logger(__name__)


class DashboardDataGenerator:
    def __init__(self):
        self.dashboard_dir = settings.DASHBOARD_DATA_DIR
        self.dashboard_dir.mkdir(parents=True, exist_ok=True)

    def generate_datasets(self, df: pd.DataFrame):
        """
        Creates aggregated summary datasets for the dashboard.
        Dashboard should only READ these parquets, not compute them.
        """
        logger.info("Generating Dashboard ready datasets...")

        # Convert mixed types to string to avoid PyArrow serialization errors
        df_safe = df.astype(str)

        # 1. Main processed dataset
        main_path = self.dashboard_dir / "processed_data.parquet"
        df_safe.to_parquet(main_path, index=False)

        # 2. Region Summary
        if "full_region" in df_safe.columns:
            region_summary = (
                df_safe.groupby("full_region").size().reset_index(name="proposal_count")
            )
            region_summary.to_parquet(
                self.dashboard_dir / "region_summary.parquet", index=False
            )

        logger.info("Dashboard datasets generated successfully.")
