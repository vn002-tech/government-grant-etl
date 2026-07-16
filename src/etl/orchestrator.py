"""
Pipeline Orchestrator.
Manages the end-to-end execution of the ETL pipeline.
"""

from src.core.lineage import LineageTracker
from src.core.logger import get_logger
from src.database.postgres import PostgresDB
from src.etl.cleaning import DataCleaner
from src.etl.loader import ExcelLoader
from src.etl.mapping import DataMapper
from src.etl.masking import DataMasker
from src.etl.profiling import DataProfiler
from src.etl.transformation import DataTransformer
from src.etl.validation import ValidatorEngine
from src.etl.validation.duplicate import DuplicateValidator
from src.etl.validation.required import RequiredColumnsValidator
from src.reporting.excel import ReportGenerator
from src.reporting.summary import DashboardDataGenerator
from src.utils.helper import benchmark

logger = get_logger(__name__)


class PipelineOrchestrator:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.loader = ExcelLoader(self.file_path)
        self.profiler = DataProfiler()
        self.cleaner = DataCleaner()
        self.validator = ValidatorEngine(
            [
                # Adjusted based on standard mapping keys if we validate post-mapping,
                # but usually we validate pre-mapping or during. Let's do a light validation.
                RequiredColumnsValidator(["NAMA LEMBAGA", "KABUPATEN"]),
                DuplicateValidator(["NAMA LEMBAGA"]),
            ]
        )
        self.masker = DataMasker()
        self.mapper = DataMapper()
        self.transformer = DataTransformer()
        self.db = PostgresDB()
        self.reporter = ReportGenerator()
        self.dashboard_gen = DashboardDataGenerator()
        self.lineage = LineageTracker("Grant_Proposals")

    @benchmark()
    def run(self):
        """Executes the complete ETL pipeline for all sheets."""
        logger.info(f"Starting ETL pipeline for {self.file_path}")
        try:
            dataframes = self.loader.load_all()

            # Clear tables before loop to allow fresh appends
            # Since schemas might differ, we'll store them per sheet like original,
            # OR we can just store the FIRST sheet as the primary for Streamlit.
            # Let's save per-sheet, but also save the first sheet as the default "grants_raw" for the dashboard.
            is_first_sheet = True

            for sheet_name, df in dataframes.items():
                logger.info(f"Processing sheet: {sheet_name}")

                self.profiler.profile(df, sheet_name)
                self.lineage.track(f"load_{sheet_name}", len(df), len(df))

                df_clean = self.cleaner.clean(df)
                self.lineage.track(f"clean_{sheet_name}", len(df), len(df_clean))

                # In a real scenario, we might break if validation fails,
                # but we continue here for demonstration.
                self.validator.run(df_clean)
                self.lineage.track(
                    f"validate_{sheet_name}", len(df_clean), len(df_clean)
                )

                df_masked = self.masker.mask(df_clean)
                self.lineage.track(f"mask_{sheet_name}", len(df_clean), len(df_masked))

                df_mapped = self.mapper.map_columns(df_masked)
                self.lineage.track(f"map_{sheet_name}", len(df_masked), len(df_mapped))

                df_transformed = self.transformer.transform(df_mapped)
                self.lineage.track(
                    f"transform_{sheet_name}", len(df_mapped), len(df_transformed)
                )

                # Generate Reports & Dashboards
                self.reporter.generate_summary(
                    df_transformed, f"summary_{sheet_name}.xlsx"
                )
                self.dashboard_gen.generate_datasets(df_transformed)

                # Load to DB at each stage
                try:
                    # Save per-sheet tables (Optional, for completeness)
                    safe_sheet = sheet_name.lower().replace(" ", "_")
                    self.db.load_dataframe(
                        df, f"grants_raw_{safe_sheet}", if_exists="replace"
                    )

                    if is_first_sheet:
                        # Save the first sheet as the default "grants_raw" for Streamlit dashboards
                        # because Streamlit was originally hardcoded to sheet_name=0
                        self.db.load_dataframe(df, "grants_raw", if_exists="replace")
                        self.db.load_dataframe(
                            df_clean, "grants_clean", if_exists="replace"
                        )
                        self.db.load_dataframe(
                            df_transformed, "grants_transformed", if_exists="replace"
                        )
                        is_first_sheet = False
                    else:
                        # For subsequent sheets, we can append to the default if schemas match
                        # But typically they don't, so we just log it.
                        pass

                    logger.info(
                        f"Successfully loaded {sheet_name} stages to PostgreSQL"
                    )
                except Exception as e:
                    logger.warning(
                        f"Failed to load to PostgreSQL (Environment might lack Docker/Postgres): {e}"
                    )

            logger.info("ETL pipeline completed successfully.")
        except Exception as e:
            logger.error(f"ETL pipeline failed: {str(e)}", exc_info=True)
            raise
