Our Python concept	--> SAP CPI / JMS equivalent
Integration message	-->  CPI message
Retry strategy	-->  Retry handling / exception subprocess design
Backoff	--> Increasing delay between attempts
Message queue	-->  JMS queue
Failed message handling	--> Error handling / dead-letter handling pattern
Retry validator	--> Custom reliability decision component
-----------------------------
Integration Failure
       |
       v
AI Agent observes error
       |
       v
Extract HTTP status code
       |
       v
Call retry_validator()
       |
       v
Receive structured decision
       |
       v
Explain recommendation
       |
       v
Human approval / execution
------------------------------------
- Jitter: Add randomness to retry delays to avoid many messages retrying simultaneously.
- Retry-After: Respect the delay requested by an API returning HTTP 429 or 503.
- Idempotency: Ensure retrying an invoice does not create duplicate invoices.
- Circuit breaker: Temporarily stop sending requests when a downstream system is consistently failing.
- DLQ monitoring: Alert the support team when messages enter the DLQ.
- Secure reprocessing: Correct the underlying issue before replaying a failed message.