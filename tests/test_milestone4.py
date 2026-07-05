import os
import sys
from pathlib import Path

# Add project root to python path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.etl.orchestrator import PipelineOrchestrator
from src.core.logger import get_logger
from src.visualization.overview import ChartGenerator
from src.etl.loader import ExcelLoader
from src.etl.mapping import DataMapper
from src.etl.transformation import DataTransformer

logger = get_logger('test_m4')

def run_test():
    file_path = project_root / 'data' / 'raw' / 'USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx'
    
    # Run Orchestrator (with DB loading commented out in its source to avoid connection errors)
    orchestrator = PipelineOrchestrator(str(file_path))
    orchestrator.run()
    
    # Test visualization generation manually
    loader = ExcelLoader(str(file_path))
    df, _ = loader.load_sheet('LP KEAGAMAAN')
    
    mapper = DataMapper()
    df = mapper.map_columns(df)
    
    transformer = DataTransformer()
    df = transformer.transform(df)
    
    chart_gen = ChartGenerator()
    chart_gen.generate_overview_chart(df)
    
    logger.info("Milestone 4 Test Completed Successfully.")

if __name__ == '__main__':
    run_test()
