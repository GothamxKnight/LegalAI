
import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

ROOT = Path(__file__).resolve().parent.parent

CHUNKS_FILE = (
    ROOT / "data" / "processed" /
    "it-act-2000_chunks.json"
)


def tokenize(text):
    """Convert text into lowercase searchable tokens."""
    return re.findall(r"\b\w+\b", text.lower())


class BM25Retriever:

    def __init__(self):
        with open(CHUNKS_FILE, encoding="utf-8") as f:
            all_chunks = json.load(f)

        # Search substantive sections by default.
        # Omitted sections will be handled separately.
        self.chunks = [
            chunk for chunk in all_chunks
            if chunk["status"] != "omitted"
        ]

        self.tokenized_corpus = [
            tokenize(
                chunk["section_title"] + " " + chunk["text"]
            )
            for chunk in self.chunks
        ]

        self.bm25 = BM25Okapi(self.tokenized_corpus)

        print(
            f"BM25 index ready: {len(self.chunks)} chunks"
        )

    def search(self, query, top_k=5):
        query_tokens = tokenize(query)

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )

        results = []

        for i in ranked_indices:
            if scores[i] <= 0:
                continue

            chunk = self.chunks[i]

            results.append({
                **chunk,
                "score": float(scores[i])
            })

            if len(results) >= top_k:
                break

        return results



if __name__ == "__main__":
    retriever = BM25Retriever()

    test_queries = [
        "punishment for identity theft",
        "What is an electronic signature?",
        "compensation for damage to computer systems",
        "What is cyber terrorism?",
        "penalty for publishing obscene material online"
    ]

    for query in test_queries:
        print("\n" + "=" * 60)
        print("QUERY:", query)

        results = retriever.search(query, top_k=3)

        for rank, result in enumerate(results, start=1):
            print(
                f"{rank}. Section {result['section_number']} "
                f"- {result['section_title']} "
                f"(Score: {result['score']:.3f})"
            )

