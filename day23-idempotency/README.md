Enterprise architecture concept: Exactly-once processing

Delivery guarantee	Meaning
At-most-once	Message is processed zero or one time.
At-least-once	Message is retried until successful; duplicates are possible.
Exactly-once	One business effect, despite retries and failures.
----------------------------------
At-least-once delivery + idempotent processing = effectively-once business outcome.
----------------------------------
Capability	----> Production requirement
Persistence	----> Database-backed idempotency records
Concurrency	----> Atomic insert / unique constraint
Status tracking	----> IN_PROGRESS, COMPLETED, FAILED
Recovery	----> Handle process crashes
Expiry	----> Define key retention policy
Payload validation	----> Same key with different payload must be rejected
Security	----> Scope keys to tenant and business operation

A production implementation should use an atomic database operation, such as a unique constraint on the idempotency key, and coordinate the processing state.

Also, do not use a simple hash of invoice details as the only production key in every scenario. A client-provided unique operation key, scoped to the tenant and operation, is generally preferable. Store a payload fingerprint separately to detect key reuse with changed data.
---------------------------------
SAP component	----> Idempotency responsibility
API Management	----> Validate and forward idempotency key
Integration Suite (CPI)	----> Maintain or coordinate duplicate handling
Event Mesh	----> Message delivery and duplicate-aware consumers
CAP application	----> Implement business-level idempotency
S/4HANA	----> Enforce business uniqueness and transaction consistency
---------------------------------
       PROCUREMENT PLATFORM
                |
                v
           AI AGENT
                |
                | Invoice + Idempotency Key
                v
         SAP API MANAGEMENT
                |
                v
      INTEGRATION / CAP LAYER
                |
                v
         IDEMPOTENCY SERVICE
                |
                v
        PERSISTENT DATABASE
                |
        +-------+--------+
        |                |
     NEW KEY         EXISTING KEY
        |                |
        v                v
   Register Key      Check Status
        |                |
        v                v
   Process Invoice   Return Existing
        |              Result
        v
      SAP CPI
        |
        v
    S/4HANA API
        |
        v
  BUSINESS DUPLICATE CHECK
        |
        v
   CREATE SAP INVOICE
        |
        v
  STORE SAP DOCUMENT ID
        |
        v
  UPDATE STATUS COMPLETED
-----------------------------------------
Technology	----> Architectural responsibility
SAP BTP CAP	---> Idempotency service and transaction orchestration
SAP HANA Cloud	---> Persistent idempotency records
SAP API Management	---> API security and request validation
SAP Integration Suite	---> Integration and controlled delivery
SAP Event Mesh	---> Asynchronous messaging, where required
SAP S/4HANA	---> Invoice creation and business duplicate validation
Monitoring	---> End-to-end traceability and alerting
-----------------------------------------
I would not rely on the AI agent alone to prevent duplicate invoice creation.

I would implement a centralized idempotency mechanism in the integration/application layer, backed by persistent storage.

Every invoice creation operation would carry a unique idempotency key, reused across retries. The integration layer would atomically register the key and maintain transaction states such as IN_PROGRESS, COMPLETED and UNKNOWN.

If a duplicate request arrives for a completed operation, the previously stored SAP document reference would be returned instead of executing the create operation again.

For uncertain outcomes caused by network timeouts, I would implement a reconciliation mechanism against S/4HANA before attempting another creation.

Finally, I would introduce SAP-side business duplicate validation, monitoring and audit logging.

My overall objective would be effectively-once business processing over an at-least-once delivery mechanism.
---------------------------------------
Step	Event	HANA status	SAP status
1	CAP receives request	IN_PROGRESS	Not created
2	CAP calls SAP	IN_PROGRESS	Processing
3	SAP creates invoice	IN_PROGRESS	CREATED
4	CAP crashes	IN_PROGRESS	CREATED
5	AI agent retries	IN_PROGRESS	CREATED
---------------------------------------
