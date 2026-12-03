
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

DATA_DIR = BASE_DIR / "data"
DOCUMENT_DIR = DATA_DIR / "banking_documents"
EVALUATION_DIR = DATA_DIR / "evaluation_questions"

VECTORSTORE_DIR = BASE_DIR / "vectorstore"
DATABASE_DIR = BASE_DIR / "database"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 700
CHUNK_OVERLAP = 100
TOP_K = 3

VECTORSTORE_DIR.mkdir(exist_ok=True)
DATABASE_DIR.mkdir(exist_ok=True)

if not DOCUMENT_DIR.exists():
    raise FileNotFoundError(
        f"Banking documents folder not found: {DOCUMENT_DIR}"
    )
