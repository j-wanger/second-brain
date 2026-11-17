---
name: Removing the runtime status tool cut medal rate
kind: finding
attached_to:
  - {to: pull-status-not-pushed-nudges, as: evidence+}
---
Removing the system-status and jobs tools together cut medal rate from 59.4% to 50.6% (+8.9 points, CI [+1.7, +15.9]); removing jobs alone changed nothing significant, so the status tool carries it (inferred).

## Sources
- notes/items/machinelearning-apple-com-research-harness-autonomous-ml-engineering.md: Appendix C

## History
- 2026-11-16 b61: created from Apple's minimal ML-engineering harness paper
