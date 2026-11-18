---
name: Scan added memory lines for injection markers and secrets
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Because saved memories load as trusted context, a scanner rejects added memory lines holding prompt-injection markers, invisible characters or credential shapes, and reports only path, line and rule name, never the matched text.

## Sources
- sources/repos/eous__turnstone-memory.md: scripts/scan.py, run over added lines; its output can land in CI logs

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
