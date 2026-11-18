---
name: Grade playbooks on blinded holdout incidents in a fresh context
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Grade an agent's playbooks by replaying blinded holdout incidents in a fresh context that never wrote the diagnosis.

## Sources
- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: the on-call kit's eval/replay.md
- sources/repos/anthropics__oncall-kit.md: eval/replay.md blinds each held-out incident to detection-time input and grades in a separate session prompted to find why the grade should be lower; gate is 70% correct-or-partial and zero harmful

## History
- 2026-11-16 b34: created from the on-call kit
- 2026-11-17 b114: Sources line from the oncall-kit repo study
