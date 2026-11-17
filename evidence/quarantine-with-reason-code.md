---
name: Quarantine unqualified records with a reason code
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
When a filter rejects candidate records, such as items below every attribution floor, write them to a separate quarantine file with a reason code instead of dropping them.

## Sources
- notes/items/arxiv-org-abs-2608-21311.md: paper 3.3; 38.0% of 4.56M candidate pull requests were quarantined, 96.9% of them branch-only

## History
- 2026-11-17 b84: created from the AI-to-AI code review study
