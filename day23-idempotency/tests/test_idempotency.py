
from src.idempotency_tool import IdempotencyTool

def test_duplicate_invoice_blocked():

    tool = IdempotencyTool()

    invoice = {
        "invoice_id": "INV-1001",
        "vendor_id": "ABC",
        "amount": 50000
    }

    first = tool.process_invoice(invoice)
    second = tool.process_invoice(invoice)

    assert first["status"] == "SUCCESS"
    assert second["status"] == "DUPLICATE"


def test_different_invoice_allowed():

    tool = IdempotencyTool()

    invoice1 = {
        "invoice_id": "INV-1001",
        "vendor_id": "ABC",
        "amount": 50000
    }

    invoice2 = {
        "invoice_id": "INV-1002",
        "vendor_id": "XYZ",
        "amount": 75000
    }

    result1 = tool.process_invoice(invoice1)
    result2 = tool.process_invoice(invoice2)

    assert result1["status"] == "SUCCESS"
    assert result2["status"] == "SUCCESS"


def test_same_invoice_key():

    tool = IdempotencyTool()

    key1 = tool.generate_key("INV-1001", "ABC", 50000)
    key2 = tool.generate_key("INV-1001", "ABC", 50000)

    assert key1 == key2
