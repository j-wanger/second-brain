---
name: A step the harness already forces earns no gate credit
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When a gate lets prior search count as evidence, credit only search tools (glob, grep, listing, shell search), never a file read: the harness already forces a read before every edit, so crediting it switches the gate off.

## Sources
- sources/repos/affaan-m__ECC.md: docs/gateguard/design-notes.md, scripts/lib/gateguard-turn-scan.js (unmeasured)

## History
- 2026-11-17 b110: created from the ECC repo study
