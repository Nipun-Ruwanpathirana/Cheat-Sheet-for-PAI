"""
Configured logger for the healthcare system.
"""
import logging
import sys

def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger with a stream handler and specific formatting.
    """
    logger = logging.getLogger(name)
    
    # Only configure if it doesn't already have handlers to prevent duplicate logs
    if not logger.handlers:
        logger.setLevel(logging.INFO) # Level INFO by default [cite: 138]
        
        # Stream handler [cite: 139]
        handler = logging.StreamHandler(sys.stdout)
        
        # Message format 
        formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
        handler.setFormatter(formatter)
        
        logger.addHandler(handler)
        
    return logger