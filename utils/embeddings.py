
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class BankingVectorStore:

    def __init__(self, model_name=None):
        """Initialize a lightweight TF-IDF retrieval system."""

        self.vectorizer = TfidfVectorizer(
            max_features=10000,
            ngram_range=(1, 2),
            strip_accents="unicode"
        )

        self.index = None
        self.chunks = []

    def create_index(self, chunks):
        """Convert document chunks into TF-IDF vectors."""

        if not chunks:
            raise ValueError("No text chunks were provided.")

        self.chunks = chunks

        texts = [chunk["text"] for chunk in chunks]

        self.index = self.vectorizer.fit_transform(texts)

        print("TF-IDF index created successfully.")
        print("Indexed chunks:", len(chunks))

        return len(chunks)

    def search(self, question, top_k=3):
        """Retrieve relevant banking document chunks."""

        if self.index is None:
            raise ValueError("Create the vector index before searching.")

        if not question or not question.strip():
            return []

        question_vector = self.vectorizer.transform([question])

        scores = cosine_similarity(
            question_vector,
            self.index
        ).flatten()

        result_count = min(top_k, len(self.chunks))

        top_indices = np.argsort(scores)[::-1][:result_count]

        results = []

        for index_position in top_indices:
            if scores[index_position] <= 0:
                continue

            result = self.chunks[index_position].copy()
            result["score"] = float(scores[index_position])

            results.append(result)

        return results
