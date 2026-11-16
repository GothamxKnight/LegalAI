
import time

from app.candidate_generator import CandidateGenerator


def main():
    generator = CandidateGenerator()
    question = "What is the punishment for identity theft?"

    start = time.perf_counter()

    evidence = generator.packager.retrieve_evidence(
        question,
        top_k=5
    )

    retrieval_time = time.perf_counter() - start

    evidence_text = "\n\n".join(
        f"[{item['evidence_id']}]\n"
        f"Section {item['section_number']}: "
        f"{item['section_title']}\n"
        f"{item['text']}"
        for item in evidence
    )

    start = time.perf_counter()

    candidate_a = generator.generate_candidate(
        question, evidence_text, "concise"
    )

    candidate_a_time = time.perf_counter() - start

    start = time.perf_counter()

    candidate_b = generator.generate_candidate(
        question, evidence_text, "detailed"
    )

    candidate_b_time = time.perf_counter() - start

    print("\n" + "=" * 50)
    print("PIPELINE PROFILING")
    print(f"Retrieval + reranking: {retrieval_time:.2f} s")
    print(f"Candidate A generation: {candidate_a_time:.2f} s")
    print(f"Candidate B generation: {candidate_b_time:.2f} s")
    print(
        "Measured subtotal:",
        f"{retrieval_time + candidate_a_time + candidate_b_time:.2f} s"
    )


if __name__ == "__main__":
    main()
