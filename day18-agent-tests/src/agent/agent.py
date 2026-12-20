# 1. LLM suggests a tool.
# 2. Agent validates the response.
# 3. Agent checks the allowlisted registry.
# 4. Agent executes the tool.
# 5. Agent returns the result or an error.

from src.agent.model import call_model
from src.agent.tools import TOOL_REGISTRY

def run_agent(user_request):

    # Step 1: Ask the LLM to select a tool
    response = call_model(
        user_request,
        list(TOOL_REGISTRY.keys())
    )

    # Step 2: Validate LLM response
    if not isinstance(response, dict):
        return {
            "status": "error",
            "error": "Malformed model response"
        }

    if response.get("type") != "tool_call":
        return {
            "status": "error",
            "error": "Invalid tool call format"
        }

    tool_name = response.get("tool_name")
    arguments = response.get("arguments")

    if not isinstance(tool_name, str) or not isinstance(arguments, dict):
        return {
            "status": "error",
            "error": "Invalid tool name or arguments"
        }

    # Step 3: Check whether tool is allowed
    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        return {
            "status": "error",
            "error": f"Unknown tool: {tool_name}"
        }

    # Step 4: Execute selected tool
    try:
        result = tool(**arguments)

        return {
            "status": "success",
            "tool_name": tool_name,
            "result": result
        }

    except Exception as error:

        return {
            "status": "error",
            "error": str(error)
        }