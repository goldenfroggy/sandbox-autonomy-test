"""Pure integer calculation helpers."""

from __future__ import annotations


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def clamp(value: int, low: int, high: int) -> int:
    """Clamp value into the closed interval [low, high]."""
    if low > high:
        raise ValueError("low must be <= high")
    if value < low:
        return low
    if value > high:
        return high
    return value
