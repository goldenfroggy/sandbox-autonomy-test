---
status: APPROVED
tier: 2
touch:
  - +src/sandbox_autonomy_test/core/counter.py
  - +tests/test_counter.py
---

# Spec: Simple counter helper

## Goal
Add a simple `Counter` class under `sandbox_autonomy_test.core.counter` for S7.15 budget-exceeded parking verification.

## Requirements
- `Counter(value: int = 0)` with `increment(step: int = 1) -> int`.
- Add unit tests in `tests/test_counter.py`.
