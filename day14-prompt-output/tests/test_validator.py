
from src.agent.validator import validate_response


def test_valid_response():

    response = """
    {
        "invoice_id": "INV1001",
        "status": "exception",
        "severity": "high",
        "variance": 15000,
        "recommendation": "Review invoice",
        "requires_human_approval": true
    }
    """

    result = validate_response(response)

    assert result["valid"] is True


def test_invalid_severity():

    response = """
    {
        "invoice_id": "INV1001",
        "status": "exception",
        "severity": "critical",
        "variance": 15000,
        "recommendation": "Review invoice",
        "requires_human_approval": true
    }
    """

    result = validate_response(response)

    assert result["valid"] is False


def test_invalid_json():

    response = "This is not JSON"

    result = validate_response(response)

    assert result["valid"] is False
