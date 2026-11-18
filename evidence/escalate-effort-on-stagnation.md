---
name: Raise reasoning effort after a long stall, backing off each time
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
In a search loop, raise the strategist's reasoning effort to high after 32 iterations without improvement, and push each later escalation further out by a backoff factor of 2.0.

## Sources
- sources/repos/chchenhui__frugalevo.md: skydiscover/config.py and controller.py (unmeasured)

## History
- 2026-11-17 b118: created from the FrugalEvo repo
