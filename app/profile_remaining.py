
import time

from app.claim_verifier import ClaimVerifier


def main():
    verifier = ClaimVerifier()

    question = "What is the punishment for identity theft?"

    # Measure candidate generation + selection together
    start = time.perf_counter()
    selected = verifier.selector.select(question)
    selection_pipeline_time = time.perf_counter() - start

    print("\nCandidate generation + selection:")
    print(f"{selection_pipeline_time:.2f} seconds")

    # Reuse the selected answer and evidence.
    # This skips candidate generation and selection.
    start = time.perf_counter()

    verified = verifier.verify(
        question,
        test_answer=selected["selected_answer"],
        evidence_override=selected["evidence"]
    )

    verification_time = time.perf_counter() - start

    print("\nClaim verification:")
    print(f"{verification_time:.2f} seconds")

    print("\nVerification status:")
    print(verified["verification_status"])

    print("\nTOTAL:")
    print(
        f"{selection_pipeline_time + verification_time:.2f} seconds"
    )
    import json

    print("\nSELECTED ANSWER:")
    print(selected["selected_answer"])

    print("\nVERIFICATION DETAILS:")
    print(
        json.dumps(
            verified["claims"],
            indent=2,
            ensure_ascii=False
        )
    )


if __name__ == "__main__":
    main()
