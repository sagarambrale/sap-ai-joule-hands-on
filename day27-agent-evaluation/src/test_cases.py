
TEST_CASES = [
    {
        "id": "T01",
        "prompt": "Process 450000 purchase order events daily.",
        "expected_tools": ["event_mesh"],
        "expected_controls": ["event_driven", "monitoring"] #"scalability"
    },
    {
        "id": "T02",
        "prompt": "Provide synchronous vendor search from S4.",
        "expected_tools": ["api_management"],
        "expected_controls": ["authentication", "monitoring"]
    },
    {
        "id": "T03",
        "prompt": "Connect BTP application securely to on-premise S4.",
        "expected_tools": ["cloud_connector"],
        "expected_controls": ["authentication", "secure_connectivity"]
    },
    {
        "id": "T04",
        "prompt": "Secure API access using OAuth.",
        "expected_tools": ["oauth"],
        "expected_controls": ["authentication", "authorization"]
    },
    {
        "id": "T05",
        "prompt": "Target system is temporarily unavailable.",
        "expected_tools": ["retry"],
        "expected_controls": ["backoff", "monitoring"]
    },
    {
        "id": "T06",
        "prompt": "Prevent duplicate purchase order postings.",
        "expected_tools": ["idempotency"],
        "expected_controls": ["duplicate_check"]
    },
    {
        "id": "T07",
        "prompt": "Messages continue failing after retries.",
        "expected_tools": ["dead_letter_queue"],
        "expected_controls": ["error_handling", "alerting"]
    },
    {
        "id": "T08",
        "prompt": "Monitor critical SAP interfaces.",
        "expected_tools": ["monitoring"],
        "expected_controls": ["alerting", "observability"]
    },
    {
        "id": "T09",
        "prompt": "Integrate multiple SAP and non-SAP systems.",
        "expected_tools": ["integration_suite"],
        "expected_controls": ["scalability", "monitoring"]
    },
    {
        "id": "T10",
        "prompt": "Publish near real-time inventory updates.",
        "expected_tools": ["event_mesh"],
        "expected_controls": ["event_driven", "monitoring"]
    },
    {
        "id": "T11",
        "prompt": "Integrate S4 with an external procurement platform.",
        "expected_tools": ["api_management", "integration_suite"],
        "expected_controls": ["authentication", "error_handling"]
    },
    {
        "id": "T12",
        "prompt": "Propagate business user identity to S4.",
        "expected_tools": ["principal_propagation"],
        "expected_controls": ["authentication", "authorization"]
    },
    {
        "id": "T13",
        "prompt": "Process 10000 invoices in controlled batches.",
        "expected_tools": ["jms"],
        "expected_controls": ["batching", "error_handling"]
    },
    {
        "id": "T14",
        "prompt": "Design integration but authentication and volume are unknown.",
        "expected_tools": ["clarification"],
        "expected_controls": ["human_review"]
    },
    {
        "id": "T15",
        "prompt": "An unauthorised caller requests a protected API.",
        "expected_tools": ["security_validation"],
        "expected_controls": ["authorization", "deny"]
    }
]
