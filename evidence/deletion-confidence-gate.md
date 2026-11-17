---
name: Delete only on high confidence; a caller not found is not proof
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
In a cleanup, delete only high-confidence cases; medium ones wait for caller or history evidence, and security, persistence and compatibility code stays by default, since a caller not found is missing evidence, not proof.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: SKILL.md confidence gate
- sources/repos/MrZoyo__deslop-GPT.md: repo study of SKILL.md; a caller not found caps a finding at MEDIUM, and apply permission does not resolve uncertainty toward deletion

## History
- 2026-11-16 b37: created from deslop
- 2026-11-17 b99: Sources line from the deslop repo study
