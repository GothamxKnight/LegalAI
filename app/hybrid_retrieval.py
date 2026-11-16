
from collections import defaultdict

from app.bm25_retriever import BM25Retriever
from app.dense_retriever import DenseRetriever


class HybridRetriever:

    def __init__(self):
        print("Initializing BM25...")
        self.bm25 = BM25Retriever()

        print("\nInitializing Dense Retriever...")
        self.dense = DenseRetriever()

    def search(self, query, top_k=5, candidate_k=20):
        # Step 1: Retrieve candidates independently
        bm25_results = self.bm25.search(
            query, top_k=candidate_k
        )

        dense_results = self.dense.search(
            query, top_k=candidate_k
        )

        # Step 2: Combine rankings using RRF
        k = 60
        scores = defaultdict(float)
        documents = {}

        for results in [bm25_results, dense_results]:
            for rank, result in enumerate(results, start=1):
                chunk_id = result["chunk_id"]

                scores[chunk_id] += 1 / (k + rank)
                documents[chunk_id] = result

        # Step 3: Sort by fused score
        ranked_ids = sorted(
            scores,
            key=lambda chunk_id: scores[chunk_id],
            reverse=True
        )

        
        # Step 4: Select the highest-ranked chunk
        # from each section to improve result diversity.

        final_results = []
        seen_sections = set()

        for chunk_id in ranked_ids:
            result = documents[chunk_id].copy()

            section_number = result["section_number"]

            # Skip additional chunks from the same section
            if section_number in seen_sections:
                continue

            seen_sections.add(section_number)

            result["rrf_score"] = scores[chunk_id]
            result.pop("score", None)

            final_results.append(result)

            if len(final_results) >= top_k:
                break

        return final_results



if __name__ == "__main__":
    retriever = HybridRetriever()

    queries = [
        "What is an electronic signature?",
        "How can I legally sign documents online?",
        "punishment for identity theft",
        "What happens if someone steals my password?"
    ]

    for query in queries:
        print("\n" + "=" * 60)
        print("QUERY:", query)

        results = retriever.search(query, top_k=5)

        for rank, result in enumerate(results, start=1):
            print(
                f"{rank}. Section {result['section_number']} "
                f"- {result['section_title']} "
                f"(RRF: {result['rrf_score']:.5f})"
            )
