from dataclasses import dataclass


@dataclass
class AgentRequest:
    task: str


@dataclass
class AgentResponse:
    success: bool
    message: str
    records_processed: int
