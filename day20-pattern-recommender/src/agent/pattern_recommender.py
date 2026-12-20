def recommend_pattern(requirements):
    """
    Recommend an integration pattern based
    on predefined architecture rules.
    """

    external_partner = requirements.get("external_partner")
    communication_type = requirements.get(
        "communication_type"
    )
    event_driven = requirements.get("event_driven")
    edi_required = requirements.get("edi_required")

    # Validate mandatory inputs
    if not isinstance(external_partner, bool):
        raise ValueError(
            "external_partner must be True or False"
        )

    if not isinstance(event_driven, bool):
        raise ValueError(
            "event_driven must be True or False"
        )

    if not isinstance(edi_required, bool):
        raise ValueError(
            "edi_required must be True or False"
        )

    if communication_type not in [
        "synchronous", "asynchronous"
    ]:
        raise ValueError(
            "Invalid communication_type"
        )

    # Rule 1: External partner requiring EDI
    if external_partner and edi_required:
        return {
            "pattern": "B2B",
            "reason": (
                "External business partner requires "
                "standardized document exchange."
            )
        }

    # Rule 2: Event-driven communication
    if event_driven:
        return {
            "pattern": "Event",
            "reason": (
                "Asynchronous event-driven communication "
                "supports loose coupling."
            )
        }

    # Rule 3: Synchronous communication
    if communication_type == "synchronous":
        return {
            "pattern": "API",
            "reason": (
                "Request-response communication "
                "requires an API-based pattern."
            )
        }

    # Rule 4: External asynchronous communication
    if external_partner:
        return {
            "pattern": "B2B",
            "reason": (
                "External business-to-business "
                "communication is required."
            )
        }

    # Rule 5: Internal application communication
    return {
        "pattern": "A2A",
        "reason": (
            "Internal application-to-application "
            "communication is suitable."
        )
    }
