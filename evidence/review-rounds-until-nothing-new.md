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
- sources/repos/alibaba__open-code-review.md: agent.go runs a fixed 2 rounds by default under an overall token budget, round 2 without the plan; stopping on a round with nothing new is not shown here; unmeasured
- sources/repos/pnpm__pnpm.md: pull-requests skill: rounds do not reliably converge, so a quiet round, not a round count, ends the loop; held in skill text, not code; unmeasured

## History
- 2026-11-16 b33: created from OpenCodeReview
- 2026-11-16 b36: Sources line from the ocr repo
- 2026-11-17 f-b112: Sources line from the open-code-review repo study, in place of the dropped later-review-rounds-drop-the-plan (verifier b112, log 15842)
- 2026-11-18 f-b149: Sources line from the pnpm repo study (verifier b149 missed item)
