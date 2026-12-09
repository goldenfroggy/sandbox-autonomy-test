---
status: APPROVED
tier: 2
touch:
  - +src/sandbox_autonomy_test/core/calc.py
  - +tests/test_calc.py
---

# Spec: Math calculation helpers

## Goal
Add pure integer calculation helpers `add` and `clamp` under `sandbox_autonomy_test.core.calc`.

## Requirements
- `add(a: int, b: int) -> int`: return `a + b`.
- `clamp(value: int, low: int, high: int) -> int`:
  - Raise `ValueError("low must be <= high")` if `low > high`.
  - Return `low` if `value < low`, `high` if `value > high`, otherwise `value`.
- Add unit tests in `tests/test_calc.py` covering normal values, boundary values, and `low > high`.
