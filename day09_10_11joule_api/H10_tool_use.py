
# H10 - Finance Agent Tool Use

invoices = {
    "INV1001": {
        "invoice_amount": 120000,
        "po_number": "4500012345",
        "supplier": "ABC Technologies"
    }
}

invoices["INV1002"] = {
    "invoice_amount": 50000,
    "po_number": "4500099999",
    "supplier": "XYZ Services"
}

purchase_orders = {
    "4500012345": {
        "po_amount": 120000,
        "status": "APPROVED"
    }
}

# Tool 1
def get_invoice(invoice_id):
    return invoices.get(invoice_id, {
        "error": "Invoice not found"
    })

# Tool 2
def get_purchase_order(po_number):
    return purchase_orders.get(po_number, {
        "error": "Purchase order not found"
    })

# Tool 3
def compare_invoice_po(invoice_amount, po_amount):
    difference = invoice_amount - po_amount

    return {
        "invoice_amount": invoice_amount,
        "po_amount": po_amount,
        "difference": difference,
        "status": (
            "MISMATCH" if difference != 0 else "MATCHED"
        )
    }

# Agent orchestration
def finance_agent(user_request, invoice_id):

    print("User request:", user_request)

    print("\nSelecting tool: get_invoice")
    invoice = get_invoice(invoice_id)

    if "error" in invoice:
        return invoice

    print("Selecting tool: get_purchase_order")
    po = get_purchase_order(invoice["po_number"])

    if "error" in po:
        return po

    print("Selecting tool: compare_invoice_po")

    result = compare_invoice_po(
        invoice["invoice_amount"],
        po["po_amount"]
    )

    return {
        "invoice_id": invoice_id,
        "supplier": invoice["supplier"],
        "analysis": result,
        "recommendation": (
            "Hold payment and request investigation"
            if result["status"] == "MISMATCH"
            else "Proceed with standard approval workflow"
        )
    }


response = finance_agent(
    "Investigate invoice INV1001",
    "INV1001"
)

print("\nFinal Agent Response:")
print(response)
