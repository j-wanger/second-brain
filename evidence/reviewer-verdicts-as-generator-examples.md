---
name: Feed reviewer verdicts back as examples for generation and filtering
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Store each reviewer verdict (approve, reject, ignore) on generated findings; show approved past findings as few-shot examples to the generator and similar rejected ones as negative examples to the filter.

## Sources
- notes/items/arxiv-org-abs-2411-07091.md: bugbug review agent: approved generated comments as examples, rejected suggestions from a feedback DB for the filter (unmeasured)

## History
- 2026-11-16 b62: created, from the bugbug code behind RevMate; past corrections shown at the filter step
