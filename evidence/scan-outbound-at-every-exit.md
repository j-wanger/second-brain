---
name: Scan outbound text at every exit, including inside wrappers
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
  - {to: promote-actions-the-harness-must-see, as: technique}
---
Scan outbound text for private information at every exit: edits, commits, issue and pull-request writes. Hooks see only the literal shell command, so wrapper scripts that call the forge CLI scan themselves and treat warnings as blocks.

## Sources
- sources/repos/nirecom__agents.md: hooks/scan-outbound.js, docs/scan-outbound.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
