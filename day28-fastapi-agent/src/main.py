
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(
    title="SAP AI Invoice Risk Agent",
    description="API for invoice risk assessment",
    version="1.0.0"
)


# Request model
class InvoiceRequest(BaseModel):

    invoice_id: str = Field(
        min_length=3,
        max_length=30
    )

    vendor_name: str = Field(
        min_length=2,
        max_length=100
    )

    amount: float = Field(
        gt=0
    )

    po_gr_match: bool


# Response model
class InvoiceResponse(BaseModel):

    invoice_id: str

    risk_level: Literal[
        "LOW", "MEDIUM", "HIGH"
    ]

    recommendation: str

    requires_human_approval: bool


# Health endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "SAP AI Invoice Agent"
    }


# Agent endpoint // Why POST instead of GET? Because we are submitting a structured business request for processing.
@app.post(
    "/agent/assess",
    response_model=InvoiceResponse
)
def assess_invoice(invoice: InvoiceRequest):

    # Basic business logic for today's exercise

    if not invoice.po_gr_match:
        risk = "HIGH"
        recommendation = "Escalate invoice for review"
        approval = True

    elif invoice.amount > 100000:
        risk = "MEDIUM"
        recommendation = "Perform additional checks"
        approval = False

    else:
        risk = "LOW"
        recommendation = "Proceed with normal processing"
        approval = False

    return InvoiceResponse(
        invoice_id=invoice.invoice_id,
        risk_level=risk,
        recommendation=recommendation,
        requires_human_approval=approval
    )

@app.get("/agent/status")
def agent_status():
    return {"status": "Agent ready"}