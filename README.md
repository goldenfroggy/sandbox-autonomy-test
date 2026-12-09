# sandbox-autonomy-test

Deterministic AI-assisted development workspace guarded by `ai-guard`.

## Setup

1. Install `ai-guard` globally:

   ```sh
   uv tool install "git+https://github.com/goldenfroggy/AI-dev-blueprint.git@engine-v0.1#subdirectory=engine"
   ```
2. Install project dependencies:

   ```sh
   uv sync
   ```

3. Verify git hooks and environment:

   ```sh
   ai-guard status
   ai-guard verify
   ```

## Daily workflow

- **Idle / human mode:** edit non-protected files, commit normally (`pre-commit` runs `ai-guard check --staged`).
- **Tier 1 (micro task):** `ai-guard task start --micro` → TDD + `ai-guard verify` → human reviews and commits → `ai-guard task done`.
- **Tier 2 (spec task):** write and approve `docs/specs/<feature>.md` → `ai-guard task start docs/specs/<feature>.md` → TDD + `ai-guard verify` → `ai-guard task review` → fresh reviewer writes `.verify/REVIEW.md` → human commits → `ai-guard task done`.
- **Protected config updates:** `ai-guard unlock` → edit → `ai-guard verify` → `git commit` → `ai-guard lock`.
- **Template updates:** `ai-guard unlock` → `copier update` → `ai-guard verify` → `git commit` → `ai-guard lock`.

## GitHub branch protection

Enable branch protection on `main` and mark `ai-guard / ai-guard` as a required status check.

## Autonomous mode (opt-in)

Autonomous auto-PR mode is enabled (`autonomy.enabled: true`) with `merge: "manual"` and `review_gates: ["local"]` by default.

1. **Configure `.blueprint.json` (`ai-guard unlock` → edit → `ai-guard verify` → commit → `ai-guard lock`):**
   - Set `autonomy.executor` (for example `"google/gemini-3.1"` or `"anthropic/claude-sonnet-4-5"`).
   - Configure at least one different-vendor local CLI in `autonomy.reviewers` (for example `"claude -p"`, `"codex exec"`, or `"gemini -p"`) when `"local"` is in `autonomy.review_gates`.
   - Choose `autonomy.review_gates` (`["local"]`, `["ci"]`, or `["local", "ci"]`); when `"ci"` is enabled, add `autonomy.ci_review.reviewers` (`provider`: `openai_compat`, `anthropic`, or `google`).
   - Keep `autonomy.merge: "manual"` for dry-run PR creation, or set `"auto"` after rulesets and tokens are in place.
2. **Configure three GitHub Rulesets** (`ai-guard doctor`, `ai-guard auto start`, and `ai-guard auto ship` fail closed if `base` is unprotected):
   - **`refs/heads/main` (`autonomy.base`):** require pull requests (`required_approving_review_count: 0` for solo `merge: "auto"`, or `1` for human approval), strict required status checks (`ai-guard`, plus `ai-guard/review` when `"ci"` is in `autonomy.review_gates`), block force pushes (`non_fast_forward`), and block deletion.
   - **`refs/tags/*`:** restrict tag creation, update, and deletion to admins / release workflows.
   - **`refs/heads/ai/*` (`autonomy.branch_prefix`):** block force pushes (`non_fast_forward`).
3. **Authenticate a narrow GitHub credential** (`gh auth login` with a fine-grained PAT or GitHub App scoped only to this repository):
   - Grant `Contents` (Read & write), `Pull requests` (Read & write), `Issues` (Read & write), and `Metadata` (Read-only).
   - Grant **no access** to `Administration`, `Workflows`, `Secrets`, `Variables`, or `Environments`.
4. **Configure CI secrets (when `enable_ci` and `"ci"` review gate are enabled):**
   - Add repository secret `AI_REVIEW_API_KEY` (or your configured `api_key_env`) for `.github/workflows/ai-review.yml`.
   - `.github/workflows/ai-red-main.yml` uses the default `GITHUB_TOKEN` (no extra PAT required).
5. **Queue tasks and run a session:**
   - Add `APPROVED` Tier 2 specs to `docs/BACKLOG.md` (specs touching protected files are refused with `needs-human`).
   - Run `ai-guard doctor`, start with `ai-guard auto start`, and inspect progress with `ai-guard auto status`. Hookless harnesses follow `docs/prompts/03-autonomous.md`.
6. **Kill switch and recovery:**
   - Run `ai-guard auto stop [--reason "..."]` at any time to halt immediately without deleting worktrees or branches.
   - If `ai-red-main.yml` pauses autonomy on a red `main`, merge/fix the revert PR, close the `autonomy-paused` issue, and run `ai-guard auto resume [--spec PATH]`.
   - For human release tags, run `ai-guard unlock` → push tag → `ai-guard lock`.

## Harness permissions (L3)

`ai-guard adapters sync` never emits `permissions.allow`. For unattended autonomous loops, you may allowlist `ai-guard auto next`, `ai-guard auto review`, `ai-guard auto ship`, `ai-guard auto status`, and `ai-guard verify` in your user-level harness settings while keeping `ai-guard unlock`, `ai-guard auto start`, `ai-guard auto resume`, `git commit`, and `git push` gated.

- **Antigravity:** Allow read-only and verify commands in user-level terminal policy; require approval for mutating commands (`ai-guard unlock`, `git commit`, `git push`).
- **Claude Code:** User-level `.claude/settings.local.json` and `disableAllHooks` override project hooks; keep hooks enabled and review permission allowlists.

