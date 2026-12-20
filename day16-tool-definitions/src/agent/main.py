#from src.agent.registry import get_available_tools

#tools = get_available_tools()

#print("AVAILABLE AGENT TOOLS")

#for tool_name in tools:
#    print(tool_name)


from src.agent.executor import execute_tool


# Test 1: Valid request
request1 = {
    "tool": "get_invoice_details",
    "arguments": {
        "invoice_id": "INV-1001"
    }
}

# Test 2: Unknown tool
request2 = {
    "tool": "delete_all_invoices",
    "arguments": {}
}

# Test 3: Missing arguments
request3 = {
    "tool": "get_invoice_details"
}

# Test 4: Invalid argument
request4 = {
    "tool": "get_invoice_details",
    "arguments": {
        "wrong_field": "INV-1001"
    }
}

# Test 5: Malformed request
request5 = "get_invoice_details"


for number, request in enumerate(
    [request1, request2, request3, request4, request5],
    start=1
):
    print(f"\n--- TEST {number} ---")
    print(execute_tool(request))
