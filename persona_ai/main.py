#!/usr/bin/env python3
"""
main.py — Main Entry Point for Persona AI
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from persona_ai.utils.logger import logger
from persona_ai.config.settings import config
from persona_ai.ui.gui import PersonaAIGUI

def main():
    """Main entry point"""
    try:
        logger.info("=" * 60)
        logger.info("PERSONA AI STARTING")
        logger.info("=" * 60)
        
        logger.info("Initializing Persona AI...")
        
        app = PersonaAIGUI(config)
        app.run()
        
        logger.info("Persona AI closed")
        
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
