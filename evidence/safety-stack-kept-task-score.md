---
name: A coding-agent safety stack left task success unchanged
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
A full safety stack (command classifier, immutable files, deterministic guardrails, security prompt) scored 17/20 on LiveCodeBench, the same as the plain harness.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: 20 problems only

## History
- 2026-11-17 b73: created from ClayBuddy; the agent ran freely inside the guards
