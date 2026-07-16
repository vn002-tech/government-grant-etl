import os
from pathlib import Path
from sqlalchemy import create_engine
from src.config.settings import settings
from src.core.logger import get_logger

logger = get_logger(__name__)

def get_engine():
    """
    Returns a SQLAlchemy engine. Tries PostgreSQL first.
    If PostgreSQL is unreachable, falls back to a persistent local SQLite file.
    """
    try:
        # Try PostgreSQL
        engine = create_engine(settings.database_url, connect_args={"connect_timeout": 3})
        # Test connection
        with engine.connect() as conn:
            pass
        return engine
    except Exception as e:
        logger.warning(f"Failed to connect to PostgreSQL. Falling back to SQLite.")
        # Fallback to local SQLite file
        sqlite_db_path = settings.DASHBOARD_DATA_DIR / "grant_etl.db"
        
        # Ensure directory exists
        os.makedirs(settings.DASHBOARD_DATA_DIR, exist_ok=True)
        
        sqlite_url = f"sqlite:///{sqlite_db_path}"
        fallback_engine = create_engine(sqlite_url)
        return fallback_engine
