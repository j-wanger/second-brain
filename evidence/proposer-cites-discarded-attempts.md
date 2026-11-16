---
name: Make the proposer cite the discarded attempts its idea resembles
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Keep a history of every proposal with its outcome (improved, kept, discarded) and score change against the parent; require the proposer to cite related discarded attempts and say how its new idea differs.

## Sources
- notes/items/arxiv-org-abs-2603-02766.md: EvoSkill append_feedback and build_proposer_query; effect not measured or ablated
- notes/items/gh-sentient-agi-evoskill.md: repo .evoskill/feedback_history.md, append-only, with delta versus parent

## History
- 2026-11-16 b26: created from EvoSkill
- 2026-11-16 b28: Sources line added, from the EvoSkill repo
