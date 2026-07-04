"""
Application configuration.

Centralizes environment variables and project-wide constants.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Output directory for generated documents
OUTPUT_DIR = BASE_DIR / "generated_docs"
OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# OpenAI Configuration
# -----------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4.1-mini"
# LLM Settings
TEMPERATURE = 0.3
MAX_OUTPUT_TOKENS = 1500

# Application Settings
APP_NAME = "Autonomous AI Agent"
APP_VERSION = "1.0.0"