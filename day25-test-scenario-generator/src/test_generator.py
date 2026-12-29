
import json
from pathlib import Path
from datetime import datetime, timezone


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "input" / "integration_blueprint.json"
OUTPUT_DIR = BASE_DIR / "output"


def load_blueprint():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_test_cases(blueprint):

    integration_name = blueprint.get(
        "integration_name", "SAP Procurement Integration"
    )

    source = blueprint.get("source_system", "SAP S/4HANA")
    target = blueprint.get(
        "target_system", "External Procurement System"
    )

    test_cases = [

        {
            "id": "TC001",
            "category": "Positive",
            "scenario": "Valid purchase order",
            "input": "Valid PO with vendor and item details",
            "expected": f"PO successfully transferred from {source} to {target}",
            "priority": "High"
        },

        {
            "id": "TC002",
            "category": "Negative",
            "scenario": "Missing vendor ID",
            "input": "PO payload without vendor ID",
            "expected": "Validation error; request rejected and logged",
            "priority": "High"
        },

        {
            "id": "TC003",
            "category": "Negative",
            "scenario": "Invalid payload format",
            "input": "Malformed JSON payload",
            "expected": "Payload rejected; error logged",
            "priority": "High"
        },

        {
            "id": "TC004",
            "category": "Volume",
            "scenario": "High-volume PO processing",
            "input": "10000 purchase orders",
            "expected": "All valid POs processed within agreed SLA",
            "priority": "High"
        },

        {
            "id": "TC005",
            "category": "Timeout",
            "scenario": "Target system timeout",
            "input": "Target system does not respond",
            "expected": "Timeout detected; controlled error handling initiated",
            "priority": "High"
        },

        {
            "id": "TC006",
            "category": "Retry",
            "scenario": "Transient target failure",
            "input": "Target returns HTTP 503",
            "expected": "Configured retry policy executed; alert if exhausted",
            "priority": "High"
        },

        {
            "id": "TC007",
            "category": "Duplicate",
            "scenario": "Duplicate PO request",
            "input": "Same PO submitted twice with same idempotency key",
            "expected": "Duplicate detected; no second PO created",
            "priority": "Critical"
        },

        {
            "id": "TC008",
            "category": "Security",
            "scenario": "Invalid OAuth2 token",
            "input": "Expired or invalid access token",
            "expected": "Request rejected; unauthorized access logged",
            "priority": "Critical"
        },

        {
            "id": "TC009",
            "category": "Recovery",
            "scenario": "Retry exhaustion and DLQ",
            "input": "Target remains unavailable after configured retries",
            "expected": "Message routed to DLQ and operational alert generated",
            "priority": "High"
        }
    ]

    return {
        "integration_name": integration_name,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_system": source,
        "target_system": target,
        "total_test_cases": len(test_cases),
        "test_cases": test_cases
    }


def save_output(result):

    OUTPUT_DIR.mkdir(exist_ok=True)

    json_file = OUTPUT_DIR / "test_matrix.json"
    md_file = OUTPUT_DIR / "test_matrix.md"

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    with open(md_file, "w", encoding="utf-8") as file:

        file.write("# Integration Test Matrix\n\n")
        file.write(f"Integration: {result['integration_name']}\n\n")
        file.write(f"Total test cases: {result['total_test_cases']}\n\n")

        file.write(
            "| ID | Category | Scenario | Expected Result | Priority |\n"
        )
        file.write(
            "|---|---|---|---|---|\n"
        )

        for case in result["test_cases"]:
            file.write(
                f"| {case['id']} | {case['category']} | "
                f"{case['scenario']} | {case['expected']} | "
                f"{case['priority']} |\n"
            )

    print(f"Generated {result['total_test_cases']} test cases")
    print(f"JSON output: {json_file}")
    print(f"Markdown output: {md_file}")


def main():

    blueprint = load_blueprint()

    result = generate_test_cases(blueprint)

    save_output(result)


if __name__ == "__main__":
    main()
