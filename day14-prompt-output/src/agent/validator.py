
import json

from pydantic import ValidationError
from src.agent.schemas import InvoiceRiskResponse


def validate_response(llm_response: str):

    try:
        # Convert JSON string into Python dictionary
        response_data = json.loads(llm_response)

        # Validate against Pydantic schema
        validated_response = (
            InvoiceRiskResponse.model_validate(response_data)
        )

        return {
            "valid": True,
            "data": validated_response.model_dump()
        }

    except json.JSONDecodeError as error:
        return {
            "valid": False,
            "error": f"Invalid JSON: {error}"
        }

    except ValidationError as error:
        return {
            "valid": False,
            "error": error.errors()
        }
