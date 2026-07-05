"""
Data Lineage Engine.
Tracks row-level changes and stage information as JSON artifacts.
"""
import json
import os
from datetime import datetime
from pathlib import Path
from src.config.settings import settings
from src.core.logger import get_logger

logger = get_logger(__name__)

class LineageTracker:
    def __init__(self, dataset_name: str):
        self.dataset_name = dataset_name
        self.lineage_dir = settings.PROJECT_ROOT / 'lineage'
        self.lineage_dir.mkdir(parents=True, exist_ok=True)

    def track(self, stage: str, input_rows: int, output_rows: int, additional_meta: dict = None):
        """
        Logs lineage for a specific stage of the ETL pipeline.
        """
        removed_rows = input_rows - output_rows
        
        lineage_data = {
            "dataset": self.dataset_name,
            "stage": stage,
            "input_rows": input_rows,
            "output_rows": output_rows,
            "removed_rows": removed_rows,
            "timestamp": datetime.now().isoformat()
        }
        
        if additional_meta:
            lineage_data.update(additional_meta)
            
        safe_dataset = "".join([c if c.isalnum() else "_" for c in self.dataset_name])
        filename = f"{safe_dataset}_{stage}.json"
        filepath = self.lineage_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(lineage_data, f, indent=4)
            
        logger.info(f"Lineage tracked for {stage} stage -> {filepath.name}")
