---
name: Reserve time for a final snapshot inside the sandbox lifetime
kind: technique
attached_to:
  - {to: snapshot-before-destructive-action, as: technique}
---
Set each prompt's wall-clock budget to the sandbox lifetime minus a reserve for a final snapshot (0.25 of lifetime, capped at 900 s), and use a separate silence timeout to detect a stalled harness, not to limit thinking.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/sandbox-runtime/src/sandbox_runtime/prompt_budgets.py and constants.py; default lifetime 7200 s (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
