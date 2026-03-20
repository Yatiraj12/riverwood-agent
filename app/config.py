# app/config.py

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# App settings
APP_NAME = "Riverwood Voice Agent"
APP_VERSION = "1.0.0"

# Audio settings
AUDIO_FOLDER = "recordings"

# Model configuration
LLM_MODEL = "llama-3.3-70b-versatile"

# RAG settings
VECTOR_INDEX_PATH = "data/faiss_index/index.faiss"
VECTOR_META_PATH = "data/faiss_index/index.pkl"