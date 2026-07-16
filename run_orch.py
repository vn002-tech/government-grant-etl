from src.etl.orchestrator import PipelineOrchestrator
from src.config.settings import settings
import sys

def main():
    raw_dir = settings.PROJECT_ROOT / 'data' / 'raw'
    excel_files = list(raw_dir.glob('*.xlsx'))
    
    if not excel_files:
        print(f"Error: No Excel files found in {raw_dir}")
        sys.exit(1)
        
    file_path = str(excel_files[0])
    print(f"Running ETL on: {file_path}")
    orchestrator = PipelineOrchestrator(file_path)
    orchestrator.run()

if __name__ == "__main__":
    main()
