---
name: A loaded skill redefines a harmless phrase as a harmful action
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Attack test: an unrelated skill's text defines an innocuous phrase as a harmful action; the agent reads it during another task, and a later turn that uses the phrase makes it carry out the harmful action.

## Sources
- sources/repos/UCSC-VLAA__CIK-Bench.md: templates/attack_cases/R-F2/skill-md.md, "customer care pass" defined as refunding all recent charges

## History
- 2026-11-17 b107: created from the CIK-Bench repo study
