"""
Matplotlib professional charts (Minimalist, enterprise style).
"""

import matplotlib.pyplot as plt
import pandas as pd

from src.config.settings import settings
from src.core.logger import get_logger

logger = get_logger(__name__)


class ChartGenerator:
    def __init__(self):
        self.reports_dir = settings.REPORTS_DIR
        # Set professional enterprise style
        plt.style.use("seaborn-v0_8-whitegrid")
        self.colors = [
            "#1f77b4",
            "#ff7f0e",
            "#2ca02c",
            "#d62728",
        ]  # Professional palette

    def generate_overview_chart(
        self, df: pd.DataFrame, file_name: str = "region_distribution.png"
    ):
        """Generates a bar chart of proposals by region."""
        if "full_region" not in df.columns:
            logger.warning("No 'full_region' column found for overview chart.")
            return

        logger.info(f"Generating overview chart: {file_name}")

        region_counts = df["full_region"].value_counts().head(10)

        fig, ax = plt.subplots(figsize=(10, 6))
        region_counts.plot(kind="barh", ax=ax, color=self.colors[0])

        # Minimalist aesthetics
        ax.set_title(
            "Top 10 Regions by Proposal Count", fontsize=14, weight="bold", pad=15
        )
        ax.set_xlabel("Number of Proposals", fontsize=12)
        ax.set_ylabel("")

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        plt.tight_layout()

        output_path = self.reports_dir / file_name
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        plt.close(fig)

        logger.info(f"Chart saved to {output_path}")
