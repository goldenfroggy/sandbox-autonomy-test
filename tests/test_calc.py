"""Unit tests for calc helpers."""

from __future__ import annotations

import pytest

from sandbox_autonomy_test.core.calc import add, clamp


def test_add() -> None:
    assert add(2, 3) == 5
    assert add(-4, 4) == 0


def test_clamp_normal_and_boundaries() -> None:
    assert clamp(5, 1, 10) == 5
    assert clamp(1, 1, 10) == 1
    assert clamp(10, 1, 10) == 10
    assert clamp(-3, 1, 10) == 1
    assert clamp(42, 1, 10) == 10


def test_clamp_invalid_bounds() -> None:
    with pytest.raises(ValueError, match="low must be <= high"):
        clamp(5, 10, 1)
