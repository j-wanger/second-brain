---
name: A trace monitor first extracts concerns without being told the defect
kind: technique
attached_to:
  - {to: gather-facts-blind-to-the-goal, as: technique}
---
Monitor agent reasoning in two passes: first extract any infrastructure concern the agent expressed without naming the known defect, then map concerns to a defect catalog, with a decoy request as a bias control.

## Sources
- sources/repos/wiser-human-experimental__evilgenie-escalation.md: verification/monitoring_classifier/README.md, pass1_prompt.py; unmeasured as a design

## History
- 2026-11-18 b163: created from the evilgenie-escalation repo study; keeps the extracting pass blind to the target defect
