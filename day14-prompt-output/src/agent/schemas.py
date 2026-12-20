from typing import Literal
from pydantic import BaseModel, ConfigDict


class InvoiceRiskResponse(BaseModel):

    model_config = ConfigDict(extra="forbid")

    invoice_id: str

    status: Literal["matched", "exception"]

    severity: Literal["low", "medium", "high"]

    variance: float

    recommendation: str

    requires_human_approval: bool
