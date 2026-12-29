
import json

from src.orchestrator import IntegrationOrchestrator


requirement = """
Integrate SAP S/4HANA purchase orders
with an external procurement platform.

Expected volume: 10000 purchase orders daily.
Processing target: less than 2 minutes.
"""


def main():

    agent = IntegrationOrchestrator(max_iterations=10)

    final_result = agent.run(requirement)

    print("\n========== FINAL AGENT OUTPUT ==========")

    print(json.dumps(final_result, indent=4))

    with open("output/final_result.json", "w") as file:
        json.dump(final_result, file, indent=4)

    print("\nOutput saved successfully.")


if __name__ == "__main__":
    main()
