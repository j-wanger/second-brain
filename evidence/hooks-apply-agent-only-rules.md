---
name: "Git hooks detect the agent and refuse agent-only hazards"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Have git hooks detect a coding agent by an environment variable it sets and refuse actions that are hazards only when the agent does them, such as amending commits or committing directly on main.

## Sources
- sources/repos/pnpm__pnpm.md: .husky/prepare-commit-msg and pre-commit test CLAUDECODE; a hook can be skipped with --no-verify, which the instruction file forbids in prose; unmeasured

## History
- 2026-11-18 b149: created from the pnpm repo study
