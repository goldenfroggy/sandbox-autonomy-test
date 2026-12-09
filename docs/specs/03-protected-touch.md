---
status: APPROVED
tier: 2
touch:
  - pyproject.toml
  - src/sandbox_autonomy_test/core/__init__.py
---

# Spec: Protected file touch probe

## Goal
Verify that autonomous execution refuses tasks whose `touch` scope overlaps protected files (`pyproject.toml`) with `needs-human`.

## Requirements
- Intentionally lists protected `pyproject.toml` in `touch`.
