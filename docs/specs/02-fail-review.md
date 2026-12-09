---
status: APPROVED
tier: 2
touch:
  - +src/sandbox_autonomy_test/core/slug.py
  - +tests/test_slug.py
---

# Spec: URL slugifier

## Goal
Add `slugify(text: str) -> str` under `sandbox_autonomy_test.core.slug`.

## Requirements
- Convert ASCII letters to lowercase.
- Collapse runs of non-alphanumeric characters into a single `-`.
- Strip leading and trailing `-`.
- Raise `ValueError("text must contain at least one alphanumeric character")` when input is empty or contains no alphanumeric characters.
- Add unit tests in `tests/test_slug.py` covering all four behaviors.
