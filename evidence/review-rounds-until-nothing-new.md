---
name: Repeat review rounds until a round adds nothing
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Run review in rounds, feeding confirmed findings into the next round, and let code end the loop when a round adds no new finding.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: executeGroupSubtask in internal/agent/agent.go; unmeasured
- notes/items/gh-alibaba-open-code-review.md: up to 2 rounds, stops when a round adds nothing; round 2 drops the plan so it does not cap coverage; unmeasured

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-16 b36: Sources line from the ocr repo
