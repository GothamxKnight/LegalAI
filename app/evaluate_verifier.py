
from app.claim_verifier import ClaimVerifier


def main():
    verifier = ClaimVerifier()

    question = "What is the punishment for identity theft?"

    
    evidence = verifier.selector.generator.packager.retrieve_evidence(
        question,
        top_k=5
    )

    

    test_cases = [
        {
            "name": "Correct punishment",
            "answer": (
                "Under Section 66C, identity theft is punishable "
                "with imprisonment up to three years and "
                "a fine up to ₹1 lakh. [E1]"
            ),
            "expected": "SUPPORTED"
        },
        {
            "name": "Incorrect imprisonment",
            "answer": (
                "Under Section 66C, identity theft is punishable "
                "with imprisonment up to ten years and "
                "a fine up to ₹1 lakh. [E1]"
            ),
            "expected": "UNSUPPORTED"
        },
        {
            "name": "Incorrect fine",
            "answer": (
                "Under Section 66C, identity theft is punishable "
                "with imprisonment up to three years and "
                "a fine up to ₹5 lakh. [E1]"
            ),
            "expected": "UNSUPPORTED"
        },
        {
            "name": "Invalid citation",
            "answer": (
                "Identity theft is punishable with imprisonment "
                "up to three years and a fine up to ₹1 lakh. [E99]"
            ),
            "expected": "UNSUPPORTED"
        },
        {
            "name": "Missing citation",
            "answer": (
                "Identity theft is punishable with imprisonment "
                "up to three years and a fine up to ₹1 lakh."
            ),
            "expected": "UNSUPPORTED"
        }
    ]

    passed = 0

    for case in test_cases:
        result = verifier.verify(
            question,
            test_answer=case["answer"],
            evidence_override=evidence
        )

        actual = result["verification_status"]
        success = actual == case["expected"]

        if success:
            passed += 1

        print("\n" + "=" * 60)
        print("TEST:", case["name"])
        print("Expected:", case["expected"])
        print("Actual:", actual)
        print("Result:", "PASS" if success else "FAIL")

        for claim in result["claims"]:
            print(
                f"  - {claim['status']}: "
                f"{claim['claim']}"
            )

    print("\n" + "=" * 60)
    print(f"VERIFIER TESTS PASSED: {passed}/{len(test_cases)}")


if __name__ == "__main__":
    main()

