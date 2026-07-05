import os
import sys
from pathlib import Path

# Add project root to python path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.etl.loader import ExcelLoader
from src.etl.cleaning import DataCleaner
from src.etl.validation import ValidatorEngine
from src.etl.validation.required import RequiredColumnsValidator
from src.etl.validation.duplicate import DuplicateValidator
from src.etl.validation.business_rule import BusinessRuleValidator
from src.etl.masking import DataMasker
from src.etl.mapping import DataMapper
from src.etl.transformation import DataTransformer
from src.core.logger import get_logger

logger = get_logger('test_m3')

def run_test():
    file_path = project_root / 'data' / 'raw' / 'USULAN_PROPOSAL_HIBAH_PERUBAHAN_2025_FINAL_5M.xlsx'
    
    loader = ExcelLoader(str(file_path))
    df, _ = loader.load_sheet('LP KEAGAMAAN')
    
    # 1. Clean
    cleaner = DataCleaner()
    df = cleaner.clean(df)
    
    # 2. Validate
    engine = ValidatorEngine([
        RequiredColumnsValidator(['NAMA LEMBAGA', 'ALAMAT LEMBAGA', 'KECAMATAN']),
        DuplicateValidator(['NAMA LEMBAGA']),
        BusinessRuleValidator()
    ])
    engine.run(df)
    
    # 3. Mask
    masker = DataMasker()
    df = masker.mask(df)
    
    # 4. Map
    mapper = DataMapper()
    df = mapper.map_columns(df)
    
    # 5. Transform
    transformer = DataTransformer()
    df = transformer.transform(df)
    
    logger.info(f"Final Data columns: {list(df.columns)}")
    logger.info("Milestone 3 Test Completed Successfully.")

if __name__ == '__main__':
    run_test()
