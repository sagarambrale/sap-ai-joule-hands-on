import pytest

from src.agent import agent

# FIXTURE: Reusable mock LLM
@pytest.fixture
def mock_llm(monkeypatch):

    def install(response):

        def fake_model(user_request, available_tools):
            return response

        monkeypatch.setattr(
            agent,
            "call_model",
            fake_model
        )

    return install


# TEST 1: Correct tool selection and execution
def test_correct_tool_execution(mock_llm):

    mock_llm({
        "type": "tool_call",
        "tool_name": "get_invoice_details",
        "arguments": {
            "invoice_id": "INV-1001"
        }
    })

    result = agent.run_agent(
        "Check invoice INV-1001"
    )

    assert result["status"] == "success"

    assert result["tool_name"] == "get_invoice_details"

    assert result["result"]["invoice_id"] == "INV-1001"

    assert result["result"]["amount"] == 50000


# TEST 2: Unknown tool handling
def test_unknown_tool(mock_llm):

    mock_llm({
        "type": "tool_call",
        "tool_name": "delete_invoice",
        "arguments": {}
    })

    result = agent.run_agent("Delete invoice")

    assert result["status"] == "error"

    assert "Unknown tool" in result["error"]


# TEST 3: Malformed LLM response
def test_malformed_response(mock_llm):

    mock_llm("This is not a valid tool response")

    result = agent.run_agent("Check invoice")

    assert result["status"] == "error"

    assert result["error"] == "Malformed model response"


# TEST 4: Invalid tool arguments
def test_invalid_arguments(mock_llm):

    mock_llm({
        "type": "tool_call",
        "tool_name": "get_invoice_details",
        "arguments": {
            "wrong_parameter": "INV-1001"
        }
    })

    result = agent.run_agent("Check invoice")

    assert result["status"] == "error"


# TEST 5: Invoice does not exist
def test_invoice_not_found(mock_llm):

    mock_llm({
        "type": "tool_call",
        "tool_name": "get_invoice_details",
        "arguments": {
            "invoice_id": "INV-9999"
        }
    })

    result = agent.run_agent("Check invoice INV-9999")

    assert result["status"] == "error"

    assert "Invoice not found" in result["error"]

#LLM receives the correct list of allowed tools
def test_agent_provides_allowed_tools(monkeypatch):

    captured = {}

    def fake_model(user_request, available_tools):

        captured["tools"] = available_tools

        return {
            "type": "tool_call",
            "tool_name": "get_invoice_details",
            "arguments": {
                "invoice_id": "INV-1001"
            }
        }

    monkeypatch.setattr(
        agent,
        "call_model",
        fake_model
    )

    agent.run_agent("Check invoice INV-1001")

    assert "get_invoice_details" in captured["tools"]

    assert len(captured["tools"]) == 1