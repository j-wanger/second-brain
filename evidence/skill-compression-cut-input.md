---
name: Compressing skills cut input with no score loss on average
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Compression cut skill bodies 39% on average and descriptions 48%, reducing end-to-end input by up to 26.8%; mean task scores were 0.684 with no skill, 0.722 with the original and 0.742 compressed.

## Sources
- notes/items/arxiv-org-abs-2603-29919.md: SkillReducer; the scoring gate is also the compression target, 47.7% of scoring is an LLM judge, and on one benchmark no skill already passes 86 of 87 tasks

## History
- 2026-11-16 b32: created from SkillReducer
