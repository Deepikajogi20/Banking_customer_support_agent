
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class BankingVectorStore:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        """Load the sentence embedding model."""
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.chunks = []

    def create_index(self, chunks):
        """Convert text chunks into vectors and build a FAISS index."""
        if not chunks:
            raise ValueError("No text chunks were provided.")

        self.chunks = chunks

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=True
        )

        embeddings = np.asarray(embeddings, dtype="float32")

        # Normalize vectors so inner-product search acts like cosine similarity.
        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)

        return len(chunks)

    def search(self, question, top_k=3):
        """Find the most relevant chunks for a customer question."""
        if self.index is None:
            raise ValueError("Create the vector index before searching.")

        if not question.strip():
            return []

        question_vector = self.model.encode(
            [question],
            convert_to_numpy=True
        )

        question_vector = np.asarray(
            question_vector,
            dtype="float32"
        )

        faiss.normalize_L2(question_vector)

        result_count = min(top_k, len(self.chunks))

        scores, indices = self.index.search(
            question_vector,
            result_count
        )

        results = []

        for score, index_position in zip(scores[0], indices[0]):
            if index_position == -1:
                continue

            result = self.chunks[index_position].copy()
            result["score"] = float(score)
            results.append(result)

        return results
