
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

# Load local environment variables
load_dotenv(BASE_DIR / ".env")

# Read API key from local .env first
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# If not available locally, read from Streamlit Cloud Secrets
if not GROQ_API_KEY:
    try:
        import streamlit as st
        GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
    except Exception:
        GROQ_API_KEY = None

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

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Configure it in .env "
        "or Streamlit Cloud Secrets."
    )
