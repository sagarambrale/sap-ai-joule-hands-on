Today's interview question

How would you ensure that an AI agent integrated with SAP S/4HANA consistently returns machine-readable responses that downstream applications can consume reliably?

Your answer should cover:
- System prompt design
- JSON response contract
- Schema validation using Pydantic
- Error handling and retry strategy
- Business validation and human-in-the-loop controls

Today's final deliverable: Prompt + Output Schema + Validation Evidence

One additional architect-level point: Today's Pydantic schema validates structure, not all business logic. In a production invoice agent, we would separately validate variance calculations, severity thresholds, payment authorization and human approval requirements. We will build towards that level progressively.
