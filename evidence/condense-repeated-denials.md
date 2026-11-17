---
name: Condense repeated hook denials so they never repeat verbatim
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Give the full multi-line denial only for the first 3 denials in a session, then a one-line denial carrying its ordinal, so consecutive denials are never textually identical.

## Sources
- sources/repos/affaan-m__ECC.md: scripts/hooks/gateguard-fact-force.js; the code comment says piled-up identical denials raise the odds of a repetition loop, without numbers

## History
- 2026-11-17 b110: created from the ECC repo study
