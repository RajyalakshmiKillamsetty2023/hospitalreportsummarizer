import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("HF_TOKEN not found in .env")

LLM_MODEL = "Qwen/Qwen2.5-7B-Instruct:together"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

UPLOAD_DIR = BASE_DIR / "data/uploads"
TEXT_DIR   = BASE_DIR / "data/extracted_text"
SUMMARY_DIR= BASE_DIR / "data/summaries"
VECTOR_DIR = str(BASE_DIR / "data/vector_store")

CHUNK_SIZE    = 1000
CHUNK_OVERLAP = 200
