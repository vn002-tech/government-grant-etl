import os
import sys
from pathlib import Path

# Add project root to python path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.etl.loader import ExcelLoader
from src.etl.profiling import DataProfiler
from src.core.logger import get_logger

logger = get_logger('test_m2')

def run_test():
    file_path = project_root / 'data' / 'raw' / 'USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx'
    
    if not file_path.exists():
        logger.error(f"File not found: {file_path}")
        return
        
    loader = ExcelLoader(str(file_path))
    profiler = DataProfiler()
    
    # Just load the first sheet for test
    try:
        df, metadata = loader.load_sheet('LP KEAGAMAAN')
        logger.info(f"Loaded DataFrame with shape {df.shape}")
        
        profile_res = profiler.profile(df, 'LP KEAGAMAAN')
        logger.info(f"Quality Score: {profile_res.quality_score}%")
        
        logger.info("Test completed successfully.")
    except Exception as e:
        logger.error(f"Test failed: {e}", exc_info=True)

if __name__ == '__main__':
    run_test()
