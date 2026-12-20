INVOICES = {
    "INV-1001": {
        "invoice_id": "INV-1001",
        "amount": 50000,
        "vendor": "ABC Technologies",
        "status": "Pending"
    },
    "INV-1002": {
        "invoice_id": "INV-1002",
        "amount": 150000,
        "vendor": "XYZ Services",
        "status": "Blocked"
    }
}


def get_invoice_details(invoice_id: str) -> dict:

    if invoice_id not in INVOICES:
        raise ValueError("Invoice not found")

    return INVOICES[invoice_id]


TOOL_REGISTRY = {
    "get_invoice_details": get_invoice_details
}
