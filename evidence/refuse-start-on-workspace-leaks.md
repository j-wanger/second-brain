---
name: Refuse to start the sandbox when the workspace holds leak or escape paths
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Before an agent sandbox starts, check the workspace and refuse to start outside allowlisted directories, when .env-style secret files are present, or inside a git worktree (a .git file instead of a directory).

## Sources
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: the author's rootless Podman sandbox (README only)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11237): moved out of refuse-run-on-escape-surfaces, whose statement is about container config
