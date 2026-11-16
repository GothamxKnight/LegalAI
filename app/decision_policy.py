
from app.claim_verifier import ClaimVerifier


class DecisionPolicy:

    def __init__(self):
        self.verifier = ClaimVerifier()

    def decide(self, query):
        result = self.verifier.verify(query)

        status = result["verification_status"]

        if status == "SUPPORTED":
            decision = "ACCEPT"
            final_answer = result["selected_answer"]

        elif status == "UNCERTAIN":
            decision = "REVIEW"
            final_answer = (
                "The available evidence does not fully "
                "support a reliable answer. "
                "Further review is required."
            )

        else:
            decision = "ABSTAIN"
            final_answer = (
                "I cannot provide a sufficiently verified "
                "answer using the available legal evidence."
            )

        return {
            "question": query,
            "decision": decision,
            "verification_status": status,
            "final_answer": final_answer,
            "claims": result.get("claims", []),
            "evidence": result.get("evidence", [])
        }


if __name__ == "__main__":

    agent = DecisionPolicy()

    query = "What is the punishment for identity theft?"

    result = agent.decide(query)

    print("\nQUESTION:")
    print(result["question"])

    print("\nDECISION:")
    print(result["decision"])

    print("\nVERIFICATION STATUS:")
    print(result["verification_status"])

    print("\nFINAL ANSWER:")
    print(result["final_answer"])

    print("\nCLAIMS CHECKED:")
    for claim in result["claims"]:
        print(
            f"- {claim['status']}: "
            f"{claim['claim']}"
        )
