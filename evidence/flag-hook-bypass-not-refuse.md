---
name: Flag a git command that skips verification hooks, without refusing it
kind: technique
attached_to:
  - {to: advise-not-gate-quality-checks, as: technique}
---
A pre-tool hook on shell commands detects git invocations that skip verification hooks, such as --no-verify, commit -n or core.hooksPath, and annotates the result with a red flag instead of refusing the command.

## Sources
- sources/repos/smixs__code-quality.md: scripts/lib/guard-bash.ts and hooks/hooks.json; unmeasured; contrast git-bypass-blocklist-leaves-routes

## History
- 2026-11-18 b156: created from the code-quality repo study
