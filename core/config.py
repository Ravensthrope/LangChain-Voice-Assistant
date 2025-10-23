"""
Configuration constants for the Voice AI Assistant
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ------------- Vector Store Configuration -------------
PERSIST_DIR = "chroma_db"
CHROMA_COLLECTION_NAME = "assistant"

# ------------- Model Configuration -------------
OPENAI_MODEL_NAME = "gpt-3.5-turbo"  # or gpt-4 if available
TEMPERATURE = 0.0
TOP_K = 4  # number of chunks to retrieve

# ------------- Speech Configuration -------------
SPEECH_TIMEOUT = 5
PHRASE_TIME_LIMIT = 12

# ------------- Text Processing Configuration -------------
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100

# ------------- Environment Variables -------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ------------- Knowledge Base Configuration -------------
KNOWLEDGE_DIR = "knowledge"
SEED_TEXT = (
    "This is Aafaq's assistant. It helps with LangChain, RAG, vector stores, and demos. "
    "It can remember prior conversation and answer based on those memory facts."
)
