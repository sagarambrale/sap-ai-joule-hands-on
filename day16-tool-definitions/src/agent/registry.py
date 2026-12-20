
from src.agent.tools import (
    get_invoice_details,
    check_po_status,
    check_goods_receipt
)

TOOL_REGISTRY = {
    "get_invoice_details": get_invoice_details,
    "check_po_status": check_po_status,
    "check_goods_receipt": check_goods_receipt
}

ALLOWED_TOOLS = [
    "get_invoice_details",
    "check_po_status",
    "check_goods_receipt"
]


def get_available_tools():
    return {
        name: function
        for name, function in TOOL_REGISTRY.items()
        if name in ALLOWED_TOOLS
    }
