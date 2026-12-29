from __future__ import annotations


def retry(fetch, sleep, attempts: int):
    """Call fetch up to attempts times. Retry only TimeoutError. Call sleep with delays 1, 2, 4 and then at most 8 seconds. Return the first success or re-raise the final error. Reject attempts below one."""
    raise NotImplementedError("Start with README.md")
