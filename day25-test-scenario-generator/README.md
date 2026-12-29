Test category	    What should be validated?
Positive	        Valid PO successfully reaches target
Negative	        Missing vendor, invalid PO, malformed payload
Volume	            10,000 POs processed within agreed SLA
Timeout	            Target system does not respond
Retry	            Transient failure triggers controlled retry
Duplicate	        Same PO/request is not created twice
-----------------------------
At-least-once message delivery + receiver-side idempotent processing = effectively-once business processing
-----------------------------
1. Receiver-side validation: The receiver is the authoritative system for determining whether the business transaction has already been created.
2. Duplicate identification: It should check whether the incoming request was previously processed.
3. Conditional processing: Create a new transaction only if the request has not already been processed.
One refinement: instead of simply rejecting every duplicate with an error, the receiver should ideally return the previously stored successful response for the same idempotency key. This makes retries safe and predictable.

