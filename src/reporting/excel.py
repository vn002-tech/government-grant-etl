"""
Reporting module for generating Excel reports.
"""

import pandas as pd

from src.config.settings import settings
from src.core.logger import get_logger

logger = get_logger(__name__)


class ReportGenerator:
    def __init__(self):
        self.reports_dir = settings.REPORTS_DIR
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def generate_summary(
        self, df: pd.DataFrame, report_name: str = "dataset_overview.xlsx"
    ):
        """Generates an overview report of the processed dataset."""
        logger.info(f"Generating summary report: {report_name}")
        report_path = self.reports_dir / report_name

        try:
            with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
                # Provide a quick summary sheet
                summary_df = pd.DataFrame(
                    {
                        "Metric": ["Total Rows", "Total Columns"],
                        "Value": [len(df), len(df.columns)],
                    }
                )
                summary_df.to_excel(writer, sheet_name="Overview", index=False)

                # Write a sample of the data
                df.head(100).to_excel(writer, sheet_name="Sample Data", index=False)

            logger.info(f"Report saved successfully at {report_path}")
        except Exception as e:
            logger.error(f"Failed to generate report: {e}")
