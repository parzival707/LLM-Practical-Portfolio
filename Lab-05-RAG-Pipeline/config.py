"""Shared configuration for Lab Sheet 5 (run locally on Windows)."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = BASE_DIR / "data" / "pdfs"
CHROMA_DIR = BASE_DIR / "data" / "chroma_db"
RESULTS_DIR = BASE_DIR / "results"

LLM_NAME = "llama3.2:3b"
EMBEDDING_NAME = "qwen3-embedding:0.6b"
COLLECTION_NAME = "lab5_university_documents"

for folder in (PDF_DIR, RESULTS_DIR):
    folder.mkdir(parents=True, exist_ok=True)
