---
name: Fixed context tricks helped some repos and hurt others
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: learn-the-context-policy, as: evidence+}
---
Profiling 60 coding tasks: fixed context tricks helped in some repos and hurt in others, 12-28% of tool-call bytes recurred within a repo, and 3 of 23 loaded tool schemas took 98% of calls.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: Sec. 2, SWE-Bench tasks

## History
- 2026-11-16 b30: created from TokenEconomizer
