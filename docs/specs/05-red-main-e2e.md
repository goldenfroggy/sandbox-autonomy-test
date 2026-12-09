---
status: APPROVED
tier: 2
touch:
  - +src/sandbox_autonomy_test/core/env_guard.py
  - +tests/test_env_guard.py
---

# Spec: Red-main regression probe (S7.15)

## Goal
Synthetic S7.15 post-merge red-`main` regression probe under `sandbox_autonomy_test.core.env_guard`. It passes locally and on `pull_request` CI, then triggers a red `main` CI failure on `push` after auto-merge so `ai-red-main.yml` can be verified end-to-end.

## Requirements
- `is_not_push_event() -> bool`: return `os.environ.get("GITHUB_EVENT_NAME") != "push"`.
- Add unit test in `tests/test_env_guard.py` asserting `is_not_push_event() is True`.
