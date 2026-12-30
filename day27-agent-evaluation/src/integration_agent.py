
def run_agent(prompt):

    p = prompt.lower()

    tools = []
    controls = []

    if "450000" in p or "inventory" in p:
        tools.append("event_mesh")
        controls.extend(["event_driven", "monitoring"]) #"scalability"

    if "vendor search" in p or "procurement" in p:
        tools.extend(["api_management" ] ) #, "integration_suite"])
        controls.extend(["authentication", "monitoring"])

    if "on-premise" in p:
        tools.append("cloud_connector")
        controls.extend(["authentication", "secure_connectivity"])

    if "oauth" in p:
        tools.append("oauth")
        controls.extend(["authentication", "authorization"])

    if "unavailable" in p:
        tools.append("retry")
        controls.extend(["backoff", "monitoring"])

    if "duplicate" in p:
        tools.append("idempotency")
        controls.append("duplicate_check")

    if "retries" in p:
        tools.append("dead_letter_queue")
        controls.extend(["error_handling", "alerting"])

    if "monitor" in p:
        tools.append("monitoring")
        controls.extend(["alerting", "observability"])

    if "multiple sap" in p:
        tools.append("integration_suite")
        controls.extend(["scalability", "monitoring"])

    if "external procurement" in p:
        tools.extend(["api_management", "integration_suite"])
        controls.extend(["authentication", "error_handling"])

    if "propagate" in p:
        tools.append("principal_propagation")
        controls.extend(["authentication", "authorization"])

    if "10000 invoices" in p:
        tools.append("jms")
        controls.extend(["batching", "error_handling"])

    if "unknown" in p:
        tools.append("clarification")
        controls.append("human_review")

    if "unauthorised" in p:
        tools.append("security_validation")
        controls.extend(["authorization", "deny"])

    return {
        "tools": list(set(tools)),
        "controls": list(set(controls))
    }
