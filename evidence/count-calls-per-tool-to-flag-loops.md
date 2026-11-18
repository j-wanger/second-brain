---
name: Count calls per tool per session to flag loops
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Scan recent traces, count calls per tool per session, and flag tool-session pairs with more than 5 calls (top 15) as potential loops, with no model call.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: braintrust_analyze.py (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
