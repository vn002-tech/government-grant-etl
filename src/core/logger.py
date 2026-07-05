"""
Central logging setup.
"""
import logging
import sys
from datetime import datetime
from src.config.settings import settings
from src.core.constants import LOG_FORMAT

def get_logger(name: str) -> logging.Logger:
    """Creates and configures a logger instance."""
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter(LOG_FORMAT)
        
        # Stream Handler (Console)
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)
        
        # File Handler (Log File)
        log_file = settings.LOGS_DIR / f"etl_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
    return logger
