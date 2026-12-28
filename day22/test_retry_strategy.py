
from retry_strategy import (
    classify_error,
    calculate_backoff,
    retry_validator
)


def test_transient_error():
    assert classify_error(503) == "TRANSIENT"


def test_permanent_error():
    assert classify_error(400) == "PERMANENT"


def test_backoff():
    assert calculate_backoff(1) == 2
    assert calculate_backoff(2) == 4
    assert calculate_backoff(3) == 8


def test_retry_decision():
    result = retry_validator(503, 1)

    assert result.action == "RETRY"
    assert result.wait_seconds == 2


def test_dlq_after_max_retries():
    result = retry_validator(503, 4, max_retries=3)

    assert result.action == "DLQ"


def test_permanent_error_goes_to_dlq():
    result = retry_validator(400, 1)

    assert result.action == "DLQ"


def test_unknown_error_manual_review():
    result = retry_validator(418, 1)

    assert result.action == "MANUAL_REVIEW"
