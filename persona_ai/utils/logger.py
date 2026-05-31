#!/usr/bin/env python3
"""
logger.py — Logging System
Tracks all events and errors
"""

import logging
import os
from datetime import datetime

def setup_logging():
    """Setup logging system"""
    
    log_dir = "data/logs"
    os.makedirs(log_dir, exist_ok=True)
    
    log_file = os.path.join(log_dir, f"persona_ai_{datetime.now().strftime("%Y-%m-%d")}.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("=" * 60)
    logger.info("Persona AI Started")
    logger.info("=" * 60)
    
    return logger

logger = setup_logging()
