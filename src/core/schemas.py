"""
Data classes or models representing expected data structures.
"""
from dataclasses import dataclass
from typing import Dict, Any, Optional
from datetime import datetime

@dataclass
class DatasetMetadata:
    sheet_name: str
    header_row_index: int
    column_count: int
    row_count: int
    import_date: datetime
    version: str

@dataclass
class ProfilingResult:
    dataset_name: str
    total_rows: int
    missing_cells: int
    duplicate_rows: int
    quality_score: float
