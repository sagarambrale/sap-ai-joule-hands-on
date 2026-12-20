
from src.agent.registry import get_available_tools


def execute_tool(tool_request: dict) -> dict:
    """
    Validate and execute an agent tool request.
    """

    # Step 1: Validate request structure
    if not isinstance(tool_request, dict):
        return {"error": "Tool request must be a dictionary"}

    tool_name = tool_request.get("tool")
    arguments = tool_request.get("arguments")

    # Step 2: Validate tool name
    if not isinstance(tool_name, str) or not tool_name:
        return {"error": "Missing or invalid tool name"}

    # Step 3: Validate arguments
    if not isinstance(arguments, dict):
        return {"error": "Arguments must be a dictionary"}

    # Step 4: Retrieve permitted tools
    available_tools = get_available_tools()

    # Step 5: Check whether tool exists and is allowed
    if tool_name not in available_tools:
        return {"error": f"Unknown or unauthorized tool: {tool_name}"}

    # Step 6: Execute tool
    try:
        result = available_tools[tool_name](**arguments)

        return {
            "tool": tool_name,
            "status": "success",
            "result": result
        }

    except TypeError as error:
        return {
            "tool": tool_name,
            "status": "error",
            "error": f"Invalid tool arguments: {error}"
        }

    except Exception as error:
        return {
            "tool": tool_name,
            "status": "error",
            "error": f"Tool execution failed: {error}"
        }
