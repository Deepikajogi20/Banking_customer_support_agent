
from groq import Groq

from config import (
    GROQ_API_KEY,
    DOCUMENT_DIR,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K
)

from utils.document_loader import load_documents
from utils.text_splitter import split_documents
from utils.embeddings import BankingVectorStore
from prompt_template import SYSTEM_PROMPT


class BankingRAGPipeline:

    def __init__(self):
        """Load documents, create the vector index and initialize Groq."""

        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is missing. Add your API key to the .env file."
            )

        self.client = Groq(api_key=GROQ_API_KEY)

        # Step 1: Load banking documents
        documents = load_documents(DOCUMENT_DIR)

        # Step 2: Split documents into smaller chunks
        self.chunks = split_documents(
            documents,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        # Step 3: Create the FAISS vector index
        self.vector_store = BankingVectorStore(EMBEDDING_MODEL)
        self.vector_store.create_index(self.chunks)

        print("Banking RAG pipeline initialized successfully.")
        print("Documents loaded:", len(documents))
        print("Text chunks created:", len(self.chunks))

    def retrieve_context(self, question):
        """Retrieve relevant document sections for a question."""

        results = self.vector_store.search(
            question,
            top_k=TOP_K
        )

        context_parts = []
        sources = []

        for result in results:
            context_parts.append(
                f"Source: {result['source']}\n"
                f"Content: {result['text']}"
            )

            if result["source"] not in sources:
                sources.append(result["source"])

        context = "\n\n".join(context_parts)

        return context, sources

    def answer_question(self, question, chat_history=None, response_language="English"):
        """Generate a grounded answer using retrieved banking information."""

        if not question or not question.strip():
            return {
                "answer": "Please enter a question.",
                "sources": []
            }

        context, sources = self.retrieve_context(question)

        user_prompt = f"""
Use the following banking document context to answer the customer.

BANKING DOCUMENT CONTEXT:
-------------------------
{context}
-------------------------

CUSTOMER QUESTION:
{question}

Answer using the context and follow the system instructions.
If the context does not provide enough information, clearly say so.
Respond in {response_language}. Keep banking terms understandable.
"""

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        # Include a small amount of recent conversation history.
        if chat_history:
            for message in chat_history[-6:]:
                role = message.get("role")
                content = message.get("content", "")

                if role in ("user", "assistant") and content:
                    messages.append({
                        "role": role,
                        "content": content
                    })

        messages.append({
            "role": "user",
            "content": user_prompt
        })

        response = self.client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.2,
            max_tokens=800
        )

        answer = response.choices[0].message.content

        return {
            "answer": answer,
            "sources": sources
        }
