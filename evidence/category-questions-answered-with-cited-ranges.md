---
name: Verify a patch through category questions answered with cited file ranges
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Write 2 to 4 verification questions, each tagged Location, Behavior, Test Evidence or Edge Cases; a read-only sub-agent answers each with FILE / RANGE evidence; a judge reads the answers and emits 0 or 1.

## Sources
- notes/items/arxiv-org-abs-2606-28436.md: Dockerless; AUC 78.3 with no questions, 81.0 with four, worse with six or eight; adds 41 to 180 s per 2308 s rollout; citations are not checked by code

## History
- 2026-11-17 b72: created from Dockerless
