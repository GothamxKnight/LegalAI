
import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent.parent
CHUNKS_FILE = ROOT / "data/processed/it-act-2000_chunks.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class DenseRetriever:

    def __init__(self):
        with open(CHUNKS_FILE, encoding="utf-8") as f:
            all_chunks = json.load(f)

        self.chunks = [
            chunk for chunk in all_chunks
            if chunk["status"] != "omitted"
        ]

        print("Loading embedding model...")
        self.model = SentenceTransformer(MODEL_NAME)

        texts = [
            chunk["section_title"] + "\n" + chunk["text"]
            for chunk in self.chunks
        ]

        print("Generating embeddings...")
        self.embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        print("Embeddings shape:", self.embeddings.shape)

    def search(self, query, top_k=5):
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )[0]

        scores = self.embeddings @ query_embedding

        ranked_indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for i in ranked_indices:
            chunk = self.chunks[int(i)]

            results.append({
                **chunk,
                "score": float(scores[i])
            })

        return results


if __name__ == "__main__":
    retriever = DenseRetriever()

    queries = [
        "What is an electronic signature?",
        "How can I legally sign documents online?",
        "punishment for identity theft",
        "What happens if someone steals my password?"
    ]

    for query in queries:
        print("\nQUERY:", query)

        results = retriever.search(query, top_k=3)

        for rank, result in enumerate(results, 1):
            print(
                f"{rank}. Section {result['section_number']} "
                f"- {result['section_title']} "
                f"(Score: {result['score']:.3f})"
            )
