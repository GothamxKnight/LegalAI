
import time
import json
from pathlib import Path

from app.decision_policy import DecisionPolicy


def main():
    print("Initializing Legal RAG Agent...")

    start = time.perf_counter()
    agent = DecisionPolicy()
    initialization_time = time.perf_counter() - start

    questions = [
        "What is the punishment for identity theft?",
        "What is an electronic signature?",
        "What is the punishment for cyber terrorism?",
        "What is the punishment for cheating by personation?"
    ]

    results = []

    for question in questions:
        print("\n" + "=" * 60)
        print("QUESTION:", question)

        start = time.perf_counter()

        try:
            response = agent.decide(question)

            elapsed = time.perf_counter() - start

            results.append({
                "question": question,
                "time_seconds": round(elapsed, 2),
                "decision": response["decision"],
                "verification_status": response["verification_status"]
            })

            print("Time:", round(elapsed, 2), "seconds")
            print("Decision:", response["decision"])
            print("Verification:", response["verification_status"])

        except Exception as error:
            elapsed = time.perf_counter() - start

            print("ERROR:", error)

            results.append({
                "question": question,
                "time_seconds": round(elapsed, 2),
                "decision": "ERROR",
                "error": str(error)
            })

    successful = [
        item["time_seconds"]
        for item in results
        if item["decision"] != "ERROR"
    ]

    average_time = (
        sum(successful) / len(successful)
        if successful else None
    )

    report = {
        "initialization_seconds": round(initialization_time, 2),
        "average_answer_seconds": (
            round(average_time, 2)
            if average_time is not None else None
        ),
        "results": results
    }

    output_path = Path("data/evaluation/benchmark.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\n" + "=" * 60)
    print("BENCHMARK SUMMARY")
    print("Initialization:", report["initialization_seconds"], "s")
    print("Average answer time:", report["average_answer_seconds"], "s")
    print("Saved to:", output_path)


if __name__ == "__main__":
    main()
