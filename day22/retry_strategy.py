
from dataclasses import dataclass
from typing import Optional


@dataclass
class RetryDecision:
    error_type: str
    action: str
    retry_attempt: int
    wait_seconds: int
    reason: str


def classify_error(status_code: int) -> str:

    transient_errors = [408, 429, 500, 502, 503, 504]

    permanent_errors = [400, 401, 403, 404, 422]

    if status_code in transient_errors:
        return "TRANSIENT"

    elif status_code in permanent_errors:
        return "PERMANENT"

    else:
        return "UNKNOWN"


def calculate_backoff(
    retry_attempt: int,
    base_delay: int = 2,
    max_delay: int = 30
) -> int:

    wait_time = base_delay * (2 ** (retry_attempt - 1))

    return min(wait_time, max_delay)


def retry_validator(
    status_code: int,
    retry_attempt: int,
    max_retries: int = 3
) -> RetryDecision:

    error_type = classify_error(status_code)

    if error_type == "PERMANENT":

        return RetryDecision(
            error_type="PERMANENT",
            action="DLQ",
            retry_attempt=retry_attempt,
            wait_seconds=0,
            reason="Permanent error. Correct the issue before reprocessing."
        )

    elif error_type == "UNKNOWN":

        return RetryDecision(
            error_type="UNKNOWN",
            action="MANUAL_REVIEW",
            retry_attempt=retry_attempt,
            wait_seconds=0,
            reason="Unknown error. Investigate before retrying."
        )

    elif retry_attempt > max_retries:

        return RetryDecision(
            error_type="TRANSIENT",
            action="DLQ",
            retry_attempt=retry_attempt,
            wait_seconds=0,
            reason="Maximum retry limit exceeded."
        )

    else:

        wait_time = calculate_backoff(retry_attempt)

        return RetryDecision(
            error_type="TRANSIENT",
            action="RETRY",
            retry_attempt=retry_attempt,
            wait_seconds=wait_time,
            reason="Temporary error. Retry after backoff."
        )


# Manual execution

if __name__ == "__main__":

    result = retry_validator(
        status_code=504,
        retry_attempt=2
    )

    print(result)
