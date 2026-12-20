
import pytest

from src.agent.pattern_recommender import recommend_pattern


def test_internal_application():
    requirements = {
        "external_partner": False,
        "communication_type": "asynchronous",
        "event_driven": False,
        "edi_required": False
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "A2A"


def test_external_edi():
    requirements = {
        "external_partner": True,
        "communication_type": "asynchronous",
        "event_driven": False,
        "edi_required": True
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "B2B"


def test_synchronous_api():
    requirements = {
        "external_partner": False,
        "communication_type": "synchronous",
        "event_driven": False,
        "edi_required": False
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "API"


def test_event_driven():
    requirements = {
        "external_partner": False,
        "communication_type": "asynchronous",
        "event_driven": True,
        "edi_required": False
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "Event"


def test_invalid_communication_type():
    requirements = {
        "external_partner": False,
        "communication_type": "invalid",
        "event_driven": False,
        "edi_required": False
    }

    with pytest.raises(ValueError):
        recommend_pattern(requirements)



def test1():
    requirements = {
            "external_partner": True,
            "communication_type": "synchronous",
            "event_driven": False,
            "edi_required": False
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "API"


def test2():
    requirements = {
        "external_partner": True,
        "communication_type": "asynchronous",
        "event_driven": False,
        "edi_required": True
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "B2B"


def test3():
    requirements = {
        "external_partner": False,
        "communication_type": "asynchronous",
        "event_driven": True,
        "edi_required": False
    }

    result = recommend_pattern(requirements)

    assert result["pattern"] == "Event"

