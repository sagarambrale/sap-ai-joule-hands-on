
# H11 - Extend Finance Invoice Investigation Skill

def investigate_invoice(invoice_amount, po_amount):

    # Existing functionality
    difference = invoice_amount - po_amount

    # Extension 1: Calculate mismatch percentage
    if po_amount <= 0:
        return {
            "error": "Invalid PO amount"
        }

    mismatch_percentage = (
        abs(difference) / po_amount
    ) * 100

    # Extension 2: Severity classification
    if mismatch_percentage == 0:
        severity = "NO_MISMATCH"

    elif mismatch_percentage <= 2:
        severity = "LOW"

    elif mismatch_percentage <= 5:
        severity = "MEDIUM"

    else:
        severity = "HIGH"

    # Extension 3: Recommended action
    if severity == "NO_MISMATCH":
        recommendation = "Proceed with standard review"

    elif severity == "LOW":
        recommendation = "Verify invoice tolerance"

    elif severity == "MEDIUM":
        recommendation = "Request finance investigation"

    else:
        recommendation = "Hold payment for human review"

    # Extension 4: Approval control
    human_approval_required = severity in ["MEDIUM", "HIGH"]

    return {
        "invoice_amount": invoice_amount,
        "po_amount": po_amount,
        "difference": difference,
        "mismatch_percentage": round(
            mismatch_percentage, 2
        ),
        "severity": severity,
        "recommendation": recommendation,
        "human_approval_required": human_approval_required
    }


# Test the extended skill
result = investigate_invoice(
    invoice_amount=130000,
    po_amount=120000
)

print("Extended Finance Skill Output:")
print(result)
