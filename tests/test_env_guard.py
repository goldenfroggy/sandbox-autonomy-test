"""Unit tests for env_guard S7.15 red-main probe."""

from __future__ import annotations

from sandbox_autonomy_test.core.env_guard import is_not_push_event


def test_is_not_push_event() -> None:
    assert is_not_push_event() is True
