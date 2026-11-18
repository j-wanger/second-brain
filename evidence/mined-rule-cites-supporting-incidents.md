---
name: Each mined playbook row cites the incidents behind it
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
  - {to: write-provenance-gate, as: technique}
---
Tag each playbook row mined from past incidents with how many incidents support it and their IDs, marking single-incident rows unverified; the setup gate opens with mechanical checks, such as the mined-ID count and no holdout IDs.

## Sources
- sources/repos/anthropics__oncall-kit.md: skills/oncall-setup/SKILL.md tags rows (seen 3×: INC-nnn, ...) or (seen 1×, unverified); the gate post must state its count and holdout-leak checks and their results

## History
- 2026-11-17 b114: created from the oncall-kit repo study
- 2026-11-17 b114: also attached to write-provenance-gate, which already held the same (seen Nx, unverified) tagging as an Implementations line from the CI article
