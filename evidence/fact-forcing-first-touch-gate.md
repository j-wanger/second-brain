---
name: Deny the first edit of each file until the agent states the facts
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-tool hook denies the first edit of each file and the first shell command until the agent presents set facts; a destructive command must list what it changes, a one-line rollback and the user's instruction quoted verbatim.

## Sources
- sources/repos/affaan-m__ECC.md: scripts/hooks/gateguard-fact-force.js; every allowance falls back to denial on any doubt (unmeasured as a design; outcomes in fact-forcing-gate-unconfirmed)

## History
- 2026-11-17 b110: created from the ECC repo study
- 2026-11-23 b177: reworked-fact-gate-asked-fewer-irrelevant (finding) attached to this technique
