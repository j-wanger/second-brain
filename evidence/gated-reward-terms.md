---
name: Gate reward terms so a passing test cannot mask other failures
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
In reward design, gate the terms so test correctness cannot mask loops or ignored advice; shape loops first, then add follow-through on advice and penalise runs with no help call.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege GRPO schedule, steps 1-80 then 81-160; the advice terms are expert-judged

## History
- 2026-11-17 b74: created from SWE-Protege
