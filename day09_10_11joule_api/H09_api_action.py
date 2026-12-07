
import json
# Mock SAP Purchase Order API response
purchase_order = {
    "PurchaseOrder": "4500012345",
    "Supplier": "ABC Technologies",
    "Currency": "INR",
    "NetAmount": 120000,
    "Status": "APPROVED"
}

# Simulate API response
def get_purchase_order(po_number):
    if po_number == "4500012345":
        return purchase_order
    return {"error": "Purchase Order not found"}

# API action execution
response = get_purchase_order("4500012345")

# Map API fields to agent context
agent_context = {
    "po_number": response.get("PurchaseOrder"),
    "supplier": response.get("Supplier"),
    "currency": response.get("Currency"),
    "po_amount": response.get("NetAmount"),
    "approval_status": response.get("Status")
}

print("API Response:")
print(json.dumps(response, indent=4))

print("\nAgent Context:")
print(json.dumps(agent_context, indent=4))
