
from src.requirements_agent import (
    IntegrationRequirements,
    validate_requirements
)


def test_all_requirements_available():

    data = IntegrationRequirements(
        source="SAP S/4HANA",
        target="Procurement Platform",
        trigger="PO Approval",
        volume="10000 per day",
        latency="2 minutes",
        security="OAuth 2.0",
        operations="Monitoring and alerts",
        missing_fields=[],
        clarification_questions=[]
    )

    result = validate_requirements(data)

    assert result == []


def test_missing_source_and_security():

    data = IntegrationRequirements(
        source="Not specified",
        target="Procurement Platform",
        trigger="PO Approval",
        volume="10000 per day",
        latency="2 minutes",
        security="Not specified",
        operations="Monitoring and alerts",
        missing_fields=["source", "security"],
        clarification_questions=[]
    )

    result = validate_requirements(data)

    assert "source" in result
    assert "security" in result


def test_missing_latency():

    data = IntegrationRequirements(
        source="SAP S/4HANA",
        target="Procurement Platform",
        trigger="PO Approval",
        volume="10000 per day",
        latency="Not specified",
        security="OAuth 2.0",
        operations="Monitoring",
        missing_fields=["latency"],
        clarification_questions=[]
    )

    result = validate_requirements(data)

    assert "latency" in result
