"""
Pipeline Orchestrator.
Manages the end-to-end execution of the ETL pipeline.
"""
from src.core.logger import get_logger
from src.utils.helper import benchmark
from src.etl.loader import ExcelLoader
from src.etl.profiling import DataProfiler
from src.etl.cleaning import DataCleaner
from src.etl.validation import ValidatorEngine
from src.etl.validation.required import RequiredColumnsValidator
from src.etl.validation.duplicate import DuplicateValidator
from src.etl.validation.business_rule import BusinessRuleValidator
from src.etl.masking import DataMasker
from src.etl.mapping import DataMapper
from src.etl.transformation import DataTransformer
from src.database.postgres import PostgresDB
from src.reporting.excel import ReportGenerator
from src.reporting.summary import DashboardDataGenerator

logger = get_logger(__name__)

class PipelineOrchestrator:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.loader = ExcelLoader(self.file_path)
        self.profiler = DataProfiler()
        self.cleaner = DataCleaner()
        self.validator = ValidatorEngine([
            # Adjusted based on standard mapping keys if we validate post-mapping, 
            # but usually we validate pre-mapping or during. Let's do a light validation.
            RequiredColumnsValidator(['NAMA LEMBAGA', 'KABUPATEN']),
            DuplicateValidator(['NAMA LEMBAGA'])
        ])
        self.masker = DataMasker()
        self.mapper = DataMapper()
        self.transformer = DataTransformer()
        self.db = PostgresDB()
        self.reporter = ReportGenerator()
        self.dashboard_gen = DashboardDataGenerator()

    @benchmark
    def run(self):
        """Executes the complete ETL pipeline for all sheets."""
        logger.info(f"Starting ETL pipeline for {self.file_path}")
        try:
            dataframes = self.loader.load_all()
            for sheet_name, df in dataframes.items():
                logger.info(f"Processing sheet: {sheet_name}")
                
                profile_res = self.profiler.profile(df, sheet_name)
                df_clean = self.cleaner.clean(df)
                
                # In a real scenario, we might break if validation fails, 
                # but we continue here for demonstration.
                self.validator.run(df_clean)
                
                df_masked = self.masker.mask(df_clean)
                df_mapped = self.mapper.map_columns(df_masked)
                df_transformed = self.transformer.transform(df_mapped)
                
                # Generate Reports & Dashboards
                self.reporter.generate_summary(df_transformed, f"summary_{sheet_name}.xlsx")
                self.dashboard_gen.generate_datasets(df_transformed)
                
                # Load to DB (Optional, assuming local postgres is running, might fail if not configured)
                # self.db.load_dataframe(df_transformed, f"grant_proposals_{sheet_name.lower().replace(' ', '_')}")
                
            logger.info("ETL pipeline completed successfully.")
        except Exception as e:
            logger.error(f"ETL pipeline failed: {str(e)}", exc_info=True)
            raise
