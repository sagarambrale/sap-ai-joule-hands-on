
import json

from src.test_cases import TEST_CASES
from src.integration_agent import run_agent
from src.evaluator import evaluate


def main():

    results = []

    for test in TEST_CASES:

        actual = run_agent(test["prompt"])

        score = evaluate(actual, test)

        result = {
            "test_id": test["id"],
            "prompt": test["prompt"],
            "actual": actual,
            "score": score
        }

        results.append(result)

        print(
            f"{test['id']} | "
            f"Score: {score['total']}/100 | "
            f"Status: "
            f"{'PASS' if score['passed'] else 'FAIL'}"
        )

    average = sum(
        r["score"]["total"] for r in results
    ) / len(results)

    report = {
        "total_tests": len(results),
        "average_score": round(average, 2),
        "passed": sum(
            r["score"]["passed"] for r in results
        ),
        "failed": sum(
            not r["score"]["passed"] for r in results
        ),
        "results": results
    }

    with open(
        "reports/evaluation_report.json",
        "w"
    ) as file:
        json.dump(report, file, indent=4)

    print("\nEvaluation completed.")
    print(f"Average score: {average:.2f}/100")
    print("Report: reports/evaluation_report.json")


if __name__ == "__main__":
    main()
