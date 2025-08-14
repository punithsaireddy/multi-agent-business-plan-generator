"""Configuration settings for the Multi-Agent Business Plan Generator."""

import os
from typing import Dict, Any

# Ollama Configuration
OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"  # You can change this to any Ollama model you have installed

# Available models (user can switch between these)
AVAILABLE_MODELS = [
    "llama3.2",
    "mistral",
    "qwen2.5:7b",
    "codellama",
    "llama3.1:8b"
]

# Agent Configuration
AGENT_CONFIG = {
    "temperature": 0.7,
    "max_tokens": 2048,
    "top_p": 0.9,
}

# Data Sources Configuration
DATA_SOURCES = {
    "google_trends": {
        "base_url": "https://pytrends.readthedocs.io/",
        "enabled": True
    },
    "yahoo_finance": {
        "enabled": True
    },
    "free_apis": {
        "newsapi": "https://newsapi.org/",  # Free tier available
        "alpha_vantage": "https://www.alphavantage.co/",  # Free tier
        "polygon": "https://polygon.io/",  # Free tier
    }
}

# Output Configuration
OUTPUT_CONFIG = {
    "pdf_template": "templates/business_plan_template.html",
    "charts_dir": "output/charts",
    "reports_dir": "output/reports"
}

# Ensure output directories exist
os.makedirs("output/charts", exist_ok=True)
os.makedirs("output/reports", exist_ok=True)
os.makedirs("templates", exist_ok=True)
