
from app.reranker import LegalReranker


class EvidencePackager:

    def __init__(self):
        self.reranker = LegalReranker()

    def retrieve_evidence(self, query, top_k=5):
        results = self.reranker.search(
            query,
            top_k=top_k
        )

        evidence = []

        for index, result in enumerate(results, start=1):
            item = {
                "evidence_id": f"E{index}",
                "document_id": result["document_id"],
                "source": "Information Technology Act, 2000",
                "section_number": result["section_number"],
                "section_title": result["section_title"],
                "chapter": result["chapter"],
                "chunk_id": result["chunk_id"],
                "page_start": result["page_start"],
                "page_end": result["page_end"],
                "status": result["status"],
                "text": result["text"],
                "rerank_score": result["rerank_score"]
            }

            evidence.append(item)

        return evidence


if __name__ == "__main__":
    packager = EvidencePackager()

    query = "What is the punishment for identity theft?"

    evidence = packager.retrieve_evidence(
        query,
        top_k=3
    )

    print("\nQUERY:", query)

    for item in evidence:
        print("\n" + "=" * 60)
        print("Evidence ID:", item["evidence_id"])
        print("Section:", item["section_number"])
        print("Title:", item["section_title"])
        print("Chunk:", item["chunk_id"])
        print(
            "Pages:",
            item["page_start"],
            "-",
            item["page_end"]
        )
        print("Status:", item["status"])
        print("Score:", round(item["rerank_score"], 3))
        print("Text preview:", item["text"][:250])
