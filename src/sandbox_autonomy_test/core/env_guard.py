"""Environment guard probe for S7.15 red-main verification."""

from __future__ import annotations

import os


def is_not_push_event() -> bool:
    """Return True unless running inside a GitHub Actions push workflow."""
    return os.environ.get("GITHUB_EVENT_NAME") != "push"
