---
name: "Test-and-fix rounds added a few points in the paper"
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
The paper reports that iterations 1 to 5 of its test-and-fix loop added about 5 to 9 points; the released code has no such feedback loop, so the gain may come from resampling and voting.

## Sources
- notes/items/arxiv-org-abs-2312-13010.md: Table 3; released code does resample-and-vote
- conflicts with: paper-repair-loop-code-votes

## History
- 2026-11-16 b55: created, from the AgentCoder paper note
