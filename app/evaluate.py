
import json
from pathlib import Path

from app.evidence import EvidencePackager


DATASET_PATH = Path("data/evaluation/test_questions.json")


def evaluate_retrieval():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        questions = json.load(file)

    packager = EvidencePackager()

    hits = 0

    for item in questions:
        question = item["question"]
        expected = set(item["expected_sections"])

        evidence = packager.retrieve_evidence(
            question,
            top_k=5
        )

        retrieved = {
            str(result["section_number"])
            for result in evidence
        }

        matched = expected.intersection(retrieved)
        success = bool(matched)

        if success:
            hits += 1

        print("\n" + "=" * 60)
        print("Question:", question)
        print("Expected sections:", sorted(expected))
        print("Retrieved sections:", sorted(retrieved))
        print("Result:", "PASS" if success else "FAIL")

    total = len(questions)
    recall = hits / total if total else 0

    print("\n" + "=" * 60)
    print("EVALUATION SUMMARY")
    print(f"Questions tested: {total}")
    print(f"Successful retrievals: {hits}")
    print(f"Hit Rate@5: {recall:.2%}")


if __name__ == "__main__":
    evaluate_retrieval()
