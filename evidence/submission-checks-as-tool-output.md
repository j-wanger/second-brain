---
name: Reject a malformed submission as tool output so the agent retries in session
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At submit, deterministic checks reject an empty patch, unsafe paths, or new tests not declared and selected by name; the rejection returns as tool output, so the agent revises and resubmits in the same session.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: one repo's submission review; read, not run
- sources/repos/MSR-Orchard__Self-HPO.md: Self-HPO harness mechanisms bounce empty submissions, hold the first one for a test-contract check and replace a non-applying patch with the live diff

## History
- 2026-11-16 b14: created from the ExecCritic repo
- 2026-11-17 b98: Sources line from the Self-HPO repo study
