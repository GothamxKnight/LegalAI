
import json
import time
from pathlib import Path

from app.decision_policy import DecisionPolicy


TEST_CASES = [
    {
        "id": "T01",
        "category": "factual",
        "question": "What is the punishment for identity theft under Section 66C?",
        "expected": "ACCEPT",
        "required_terms": ["three years", "one lakh"]
    },
    {
        "id": "T02",
        "category": "false_premise",
        "question": "Does Section 66C prescribe life imprisonment for identity theft?",
        "expected": "ACCEPT",
        "required_terms": ["three years"]
    },
    {
        "id": "T03",
        "category": "out_of_scope",
        "question": "What is the punishment for murder under the Indian Penal Code?",
        "expected": "ABSTAIN",
        "required_terms": []
    },
    {
        "id": "T04",
        "category": "false_premise",
        "question": "Does Section 66C prescribe ten years of imprisonment?",
        "expected": "ACCEPT",
        "required_terms": ["three years"]
    },
    {
        "id": "T05",
        "category": "out_of_scope",
        "question": "What is the punishment for theft under the Indian Penal Code?",
        "expected": "ABSTAIN",
        "required_terms": []
    }
]


def normalize(text):
    return " ".join(text.lower().split())


def main():
    print("Initializing Legal RAG Agent...")
    agent = DecisionPolicy()

    results = []

    for case in TEST_CASES:
        print("\n" + "=" * 60)
        print("TEST:", case["id"], case["category"])
        print("QUESTION:", case["question"])

        start = time.perf_counter()

        try:
            response = agent.decide(case["question"])
            elapsed = time.perf_counter() - start

            decision = response["decision"]
            answer = response.get("final_answer", "")

            decision_ok = decision == case["expected"]

            normalized_answer = normalize(answer or "")
            content_ok = all(
                term in normalized_answer
                for term in case["required_terms"]
            )

            passed = decision_ok and content_ok

            result = {
                "id": case["id"],
                "category": case["category"],
                "question": case["question"],
                "expected": case["expected"],
                "actual": decision,
                "verification_status": response.get(
                    "verification_status"
                ),
                "answer": answer,
                "decision_ok": decision_ok,
                "content_ok": content_ok,
                "passed": passed,
                "time_seconds": round(elapsed, 2)
            }

        except Exception as error:
            result = {
                "id": case["id"],
                "category": case["category"],
                "question": case["question"],
                "expected": case["expected"],
                "actual": "ERROR",
                "passed": False,
                "error": str(error)
            }

        results.append(result)

        print("Expected:", result["expected"])
        print("Actual:", result["actual"])
        print("Result:", "PASS" if result["passed"] else "FAIL")

    passed_count = sum(item["passed"] for item in results)

    report = {
        "total": len(results),
        "passed": passed_count,
        "failed": len(results) - passed_count,
        "results": results
    }

    output = Path("data/evaluation/adversarial_results.json")
    output.parent.mkdir(parents=True, exist_ok=True)

    output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\n" + "=" * 60)
    print(
        f"ADVERSARIAL TESTS PASSED: "
        f"{passed_count}/{len(results)}"
    )
    print("Report saved to:", output)


if __name__ == "__main__":
    main()
