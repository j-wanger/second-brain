---
name: Reject a malformed submission as tool output so the agent retries in session
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At submit, deterministic checks reject an empty patch, unsafe paths, or new tests not declared and selected by name; the rejection returns as tool output, so the agent revises and resubmits in the same session.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's submission review; read, not run

## History
- 2026-11-16 b14: created from the ExecCritic repo
