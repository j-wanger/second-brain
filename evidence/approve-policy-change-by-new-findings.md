---
name: Auto-approve a boundary change only if it adds no new finding
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Check each proposed policy change with yes-or-no queries (such as new credentialed reach or new HTTP methods), with no severity scores; approve it automatically only when it adds no new finding against the baseline, otherwise a person decides.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's Z3 prover, four queries; unmeasured
- sources/repos/NVIDIA__OpenShell.md: Z3 prover run on baseline and merged policy, only new findings surfaced; empty delta auto-approves as system:auto, and the audit says no new findings, never safe; unmeasured

## History
- 2026-11-16 b22: created from OpenShell
- 2026-11-17 b100: Sources line from the OpenShell repo study
