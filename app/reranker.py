
from sentence_transformers import CrossEncoder

from app.hybrid_retrieval import HybridRetriever


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"


class LegalReranker:

    def __init__(self):
        print("Initializing hybrid retriever...")
        self.retriever = HybridRetriever()

        print("\nLoading cross-encoder...")
        self.model = CrossEncoder(MODEL_NAME)

    def search(self, query, top_k=5, candidate_k=20):

        # Retrieve a larger pool of candidates
        candidates = self.retriever.search(
            query,
            top_k=candidate_k,
            candidate_k=40
        )

        if not candidates:
            return []

        # Build query-passage pairs
        pairs = [
            (
                query,
                candidate["section_title"]
                + "\n"
                + candidate["text"]
            )
            for candidate in candidates
        ]

        # Calculate cross-encoder relevance scores
        scores = self.model.predict(pairs)

        # Attach scores to candidates
        for candidate, score in zip(candidates, scores):
            candidate["rerank_score"] = float(score)

        # Sort by cross-encoder score
        ranked = sorted(
            candidates,
            key=lambda x: x["rerank_score"],
            reverse=True
        )

        return ranked[:top_k]


if __name__ == "__main__":
    reranker = LegalReranker()

    queries = [
        "What is an electronic signature?",
        "How can I legally sign documents online?",
        "punishment for identity theft",
        "What happens if someone steals my password?"
    ]

    for query in queries:
        print("\n" + "=" * 60)
        print("QUERY:", query)

        results = reranker.search(query)

        for rank, result in enumerate(results, start=1):
            print(
                f"{rank}. Section {result['section_number']} "
                f"- {result['section_title']} "
                f"(Score: {result['rerank_score']:.3f})"
            )
