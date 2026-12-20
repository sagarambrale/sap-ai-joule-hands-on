
from src.agent.prompts import SYSTEM_PROMPT
from src.agent.validator import validate_response


# Simulated LLM output
llm_response = """
{
        "invoice_id": "INV1001",
        "status": "exception",
        "severity": "high",
        "variance": 15000,
        "recommendation": "Review invoice",
        "requires_human_approval": true
}
"""

print("SYSTEM PROMPT:")
print(SYSTEM_PROMPT)

print("\nVALIDATION RESULT:")

result = validate_response(llm_response)

print(result)
