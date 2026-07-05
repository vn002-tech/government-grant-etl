"""
Column and business logic mapping module.
"""
import pandas as pd
from typing import Dict
from src.core.logger import get_logger

logger = get_logger(__name__)

class DataMapper:
    def __init__(self, mapping_dict: Dict[str, str] = None):
        # Default fallback mapping based on common variations
        self.mapping_dict = {k.upper(): v for k, v in (mapping_dict or {}).items()}
        
        # Standard schema columns
        self.standard_columns = {
            'NAMA LEMBAGA': 'institution_name',
            'ALAMAT': 'address',
            'ALAMAT LEMBAGA': 'address',
            'DESA': 'village',
            'KECAMATAN': 'district',
            'KABUPATEN': 'city',
            'NAMA KEPALA': 'head_name',
            'NAMA KEPALA LEMBAGA': 'head_name',
            'NO HP': 'phone_number',
            'NO HP KEPALA': 'phone_number',
            'KEGUNAAN': 'purpose',
            'TANGGAL': 'proposal_date',
            'TANGGAL PROPOSAL': 'proposal_date'
        }

    def map_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Mapping columns to standard schema.")
        
        new_columns = {}
        for col in df.columns:
            col_upper = str(col).upper().strip()
            # Explicit mapping overrides
            if col_upper in self.mapping_dict:
                new_columns[col] = self.mapping_dict[col_upper]
            else:
                # Substring matching for flexible mapping
                matched = False
                for std_key, std_val in self.standard_columns.items():
                    if std_key in col_upper:
                        new_columns[col] = std_val
                        matched = True
                        break
                if not matched:
                    # Fallback: lowercase and replace spaces
                    new_columns[col] = col_upper.lower().replace(' ', '_')
                    
        df = df.rename(columns=new_columns)
        logger.info(f"Mapped columns: {list(df.columns)}")
        return df
