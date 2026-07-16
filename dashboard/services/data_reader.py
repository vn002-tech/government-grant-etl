import pandas as pd
from typing import Optional
from sqlalchemy import create_engine
from src.database.connection import get_engine

# Global engine for the dashboard
engine = get_engine()

def load_processed_data() -> pd.DataFrame:
    """Load the main processed dataset from PostgreSQL. Returns empty DataFrame on failure."""
    try:
        df = pd.read_sql("SELECT * FROM grants_transformed", engine)
        return df
    except Exception:
        return pd.DataFrame()

def load_region_summary() -> pd.DataFrame:
    """Load the regional summary dataset. Normally from DB, but we can aggregate on the fly here."""
    try:
        df = pd.read_sql("SELECT kabupaten, COUNT(*) as count, SUM(budget) as total_budget FROM grants_transformed GROUP BY kabupaten", engine)
        return df
    except Exception:
        return pd.DataFrame()
