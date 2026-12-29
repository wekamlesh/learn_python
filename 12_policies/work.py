from __future__ import annotations
from typing import Protocol


class Policy(Protocol):
    def quote(self, units: int) -> int: ...


def shipping(units: int, policy: Policy) -> int:
    """Reject negative units with ValueError. Otherwise call the supplied policy.quote exactly once, even for zero units. Return its result."""
    raise NotImplementedError("Start with README.md")
