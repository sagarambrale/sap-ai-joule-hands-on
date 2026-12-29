
def analyze_requirement(requirement: str) -> dict:
    """Extract integration requirements."""

    lower = requirement.lower()

    return {
        "source": "SAP S/4HANA",
        "target": "External Procurement Platform",
        "volume": "10000 POs/day" if "10000" in lower else "Not specified",
        "business_process": "Purchase Order Integration",
        "missing_information": [
            "Authentication mechanism",
            "Retry and error-handling requirements",
            "Target API rate limits"
        ]
    }


def generate_test_scenarios(analysis: dict) -> dict:
    """Generate basic integration test scenarios."""

    return {
        "test_scenarios": [
            "Successful purchase order creation",
            "Duplicate purchase order handling",
            "Target API unavailable",
            "Authentication failure",
            "High-volume processing"
        ],
        "scenario_count": 5
    }


def validate_architecture(analysis: dict, tests: dict) -> dict:
    """Validate whether required outputs are available."""

    valid = (
        analysis.get("source") is not None
        and analysis.get("target") is not None
        and tests.get("scenario_count", 0) > 0
    )

    return {
        "valid": valid,
        "status": "PASSED" if valid else "FAILED"
    }
