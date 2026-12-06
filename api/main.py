
from contextlib import asynccontextmanager
from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# =====================================
# PROJECT PATH CONFIGURATION
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from rag_pipeline import BankingRAGPipeline


# =====================================
# SUPPORTED LANGUAGES
# =====================================

SUPPORTED_LANGUAGES = [
    "English",
    "Telugu",
    "Tamil",
    "Hindi",
    "Malayalam",
    "Kannada",
]


# =====================================
# FASTAPI LIFESPAN
# =====================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Initialize the existing RAG pipeline once
    app.state.bot = BankingRAGPipeline()

    yield

    # Clean up after application shutdown
    app.state.bot = None


# =====================================
# FASTAPI APPLICATION
# =====================================

app = FastAPI(
    title="SmartBank AI REST API",
    description="REST API for the SmartBank AI banking support assistant",
    version="1.0.0",
    lifespan=lifespan,
)


# =====================================
# CORS CONFIGURATION
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


# =====================================
# REQUEST MODEL
# =====================================

class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    language: str = Field(
        default="English"
    )

    chat_history: list[dict] = Field(
        default_factory=list
    )


# =====================================
# RESPONSE MODEL
# =====================================

class ChatResponse(BaseModel):

    answer: str
    sources: list[str]
    language: str


# =====================================
# ROOT ENDPOINT
# =====================================

@app.get("/")
def root():

    return {
        "message": "Welcome to SmartBank AI REST API",
        "status": "running",
        "docs": "/docs",
        "supported_languages": SUPPORTED_LANGUAGES,
    }


# =====================================
# HEALTH CHECK ENDPOINT
# =====================================

@app.get("/api/health")
def health():

    bot = getattr(app.state, "bot", None)

    return {
        "status": "healthy" if bot else "initializing",
        "rag_initialized": bot is not None,
        "project": "SmartBank AI",
        "supported_languages": SUPPORTED_LANGUAGES,
    }


# =====================================
# CHAT ENDPOINT
# =====================================

@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    bot = getattr(app.state, "bot", None)

    # Check whether RAG is initialized
    if bot is None:

        raise HTTPException(
            status_code=503,
            detail="SmartBank AI is not ready yet.",
        )

    # Validate selected language
    if request.language not in SUPPORTED_LANGUAGES:

        raise HTTPException(
            status_code=422,
            detail="Please select a supported language.",
        )

    try:

        # Generate answer using existing RAG pipeline
        result = bot.answer_question(
            question=request.question,
            chat_history=request.chat_history,
            response_language=request.language,
        )

        return ChatResponse(
            answer=result["answer"],
            sources=result.get("sources", []),
            language=request.language,
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question right now.",
        )
