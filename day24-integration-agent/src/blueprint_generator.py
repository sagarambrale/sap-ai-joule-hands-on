
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "input" / "requirements.json"
OUTPUT_DIR = BASE_DIR / "output"


def load_requirements():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        requirements = json.load(file)

    required_fields = [
        "integration_name",
        "source_system",
        "target_system",
        "business_event",
        "authentication"
    ]

    missing = [
        field for field in required_fields
        if not requirements.get(field)
    ]

    if missing:
        raise ValueError(f"Missing requirements: {missing}")

    return requirements


def generate_blueprint(req):

    steps = [
        {
            "step": 1,
            "name": "Receive Purchase Order Event",
            "component": "Sender Adapter",
            "adapter_recommendation": "HTTPS or supported event ingress",
            "purpose": "Receive PO event from S/4HANA"
        },
        {
            "step": 2,
            "name": "Authentication",
            "component": "Security",
            "purpose": f"Validate {req['authentication']} authentication"
        },
        {
            "step": 3,
            "name": "Validate Message",
            "component": "Content Validation",
            "purpose": "Validate mandatory PO fields and payload structure"
        },
        {
            "step": 4,
            "name": "Idempotency Check",
            "component": "Idempotency Service",
            "purpose": "Check PO business key and event identity before processing"
        },
        {
            "step": 5,
            "name": "Message Mapping",
            "component": "Message Mapping",
            "purpose": "Transform S/4HANA PO structure into target structure"
        },
        {
            "step": 6,
            "name": "Route and Deliver",
            "component": "Receiver Adapter",
            "adapter_recommendation": "HTTPS",
            "purpose": "Send transformed PO to procurement platform"
        }
    ]

    error_path = {
        "exception_subprocess": True,
        "business_errors": [
            "Missing mandatory PO fields",
            "Invalid PO data"
        ],
        "technical_errors": [
            "Connection timeout",
            "HTTP 5xx response",
            "Temporary network failure"
        ],
        "retry": {
            "enabled": req.get("retry_required", False),
            "max_attempts": req.get("retry_attempts", 3),
            "strategy": "Exponential backoff",
            "note": "Retry only eligible transient failures"
        },
        "dead_letter_queue": req.get(
            "dead_letter_queue", False
        ),
        "alerting": req.get("alerting_required", False)
    }

    blueprint = {
        "metadata": {
            "integration_name": req["integration_name"],
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "status": "Draft - Architecture Review Required",
            "deployable": False
        },
        "business_context": {
            "scenario": req["business_scenario"],
            "source": req["source_system"],
            "target": req["target_system"],
            "event": req["business_event"],
            "pattern": req["integration_pattern"],
            "daily_volume": req["daily_volume"],
            "latency": req["latency_requirement"]
        },
        "integration_flow": steps,
        "routing": {
            "success_route": "Continue to receiver adapter",
            "business_exception": "Reject and report invalid message",
            "technical_exception": "Retry eligible transient failures",
            "duplicate_route": "Suppress duplicate processing"
        },
        "error_handling": error_path,
        "security": {
            "authentication": req["authentication"],
            "credential_storage": "Secure credential management",
            "transport_security": "TLS"
        },
        "non_functional_requirements": {
            "idempotency": req["idempotency_required"],
            "monitoring": req["monitoring_required"],
            "daily_volume": req["daily_volume"]
        },
        "architecture_review": [
            "Confirm supported S/4HANA event mechanism",
            "Validate adapter and authentication configuration",
            "Confirm target API limits and throughput",
            "Define idempotency key and persistence strategy",
            "Validate retry, DLQ and replay design",
            "Define monitoring and alert thresholds"
        ]
    }

    return blueprint


def generate_markdown(blueprint):

    metadata = blueprint["metadata"]
    context = blueprint["business_context"]

    lines = [
        "# SAP Integration Blueprint",
        "",
        f"## Integration: {metadata['integration_name']}",
        "",
        f"**Status:** {metadata['status']}",
        f"**Deployable:** {metadata['deployable']}",
        "",
        "## Business Context",
        f"- Source: {context['source']}",
        f"- Target: {context['target']}",
        f"- Event: {context['event']}",
        f"- Pattern: {context['pattern']}",
        f"- Daily volume: {context['daily_volume']}",
        "",
        "## Integration Flow"
    ]

    for step in blueprint["integration_flow"]:
        lines.append(
            f"{step['step']}. **{step['name']}** "
            f"- {step['component']}: {step['purpose']}"
        )

    lines.extend([
        "",
        "## Routing",
        f"- Success: {blueprint['routing']['success_route']}",
        f"- Business exception: {blueprint['routing']['business_exception']}",
        f"- Technical exception: {blueprint['routing']['technical_exception']}",
        f"- Duplicate: {blueprint['routing']['duplicate_route']}",
        "",
        "## Error Handling",
        f"- Retry attempts: {blueprint['error_handling']['retry']['max_attempts']}",
        f"- Strategy: {blueprint['error_handling']['retry']['strategy']}",
        f"- DLQ enabled: {blueprint['error_handling']['dead_letter_queue']}",
        "",
        "## Architecture Review Checklist"
    ])

    for item in blueprint["architecture_review"]:
        lines.append(f"- [ ] {item}")

    return "\n".join(lines)


def main():

    OUTPUT_DIR.mkdir(exist_ok=True)

    requirements = load_requirements()
    blueprint = generate_blueprint(requirements)

    json_file = OUTPUT_DIR / "integration_blueprint.json"
    markdown_file = OUTPUT_DIR / "integration_blueprint.md"

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(blueprint, file, indent=4)

    with open(markdown_file, "w", encoding="utf-8") as file:
        file.write(generate_markdown(blueprint))

    print("\nIntegration Blueprint Generated Successfully!")
    print(f"JSON: {json_file}")
    print(f"Markdown: {markdown_file}")
    print("\nFlow Steps:", len(blueprint["integration_flow"]))
    print("Deployable:", blueprint["metadata"]["deployable"])


if __name__ == "__main__":
    main()
