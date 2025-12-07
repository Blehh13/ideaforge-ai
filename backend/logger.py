"""
Logging configuration for IdeaForge backend.
"""
import logging
import sys
from config import settings


def setup_logging():
    """Configure application logging."""
    
    # Create logger
    logger = logging.getLogger("ideaforge")
    logger.setLevel(getattr(logging, settings.log_level.upper()))
    
    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, settings.log_level.upper()))
    
    # Create formatter
    formatter = logging.Formatter(settings.log_format)
    console_handler.setFormatter(formatter)
    
    # Add handler to logger
    logger.addHandler(console_handler)
    
    return logger


# Export logger instance
logger = setup_logging()
