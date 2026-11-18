---
name: Give each agent step its own permission profile
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
In a chain of automated agent steps, give each step a named permission profile: read-only plus a temp directory for triage, workspace write for a fix, each with its own network domain allowlist, and read-only by default.

## Sources
- sources/repos/astral-sh__uv.md: agents/codex/config.toml profiles selected per workflow step; unmeasured

## History
- 2026-11-17 b115: created from the uv repo study
