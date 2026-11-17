---
name: Decide ambiguities and log rulings; stop only on irreversible acts
kind: technique
attached_to:
  - {to: notify-owner-only-when-needed-or-ended, as: technique}
---
An unattended controller decides ambiguities itself and logs each ruling as what, why and cost if wrong; only an irreversible, security-sensitive or outside action, or a broken plan, stops it for the owner.

## Sources
- notes/items/gh-obra-superpowers.md: subagent-driven-development skill (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: an unattended run's runbook makes the call most consistent with locked decisions, records it as Decided autonomously (review me) with the rationale, and continues; unmeasured

## History
- 2026-11-16 b57: created from Superpowers
- 2026-11-17 b93: Sources line added from the OpenSpec repo study
