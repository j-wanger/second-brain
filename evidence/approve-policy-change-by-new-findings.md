---
name: Auto-approve a boundary change only if it adds no new finding
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Check each proposed policy change with yes-or-no queries (such as new credentialed reach or new HTTP methods), with no severity scores; approve it automatically only when it adds no new finding against the baseline, otherwise a person decides.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's Z3 prover, four queries; unmeasured

## History
- 2026-11-16 b22: created from OpenShell
