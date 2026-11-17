---
name: Label a failure's cause Cannot Determine rather than guess
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
When labelling an agent failure from its log, record symptom, cause, damage and resolution, give each cause an evidence tier, and choose Cannot Determine, alone, over any cause the log does not directly or contextually support.

## Sources
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: misalignment-annotation/annotation_prompt.md (unmeasured)

## History
- 2026-11-17 b99: created from the misalignment replication repo
- 2026-11-17 f-b99: also attached to grader-surfaces-uncertainty (verifier b99, log 14413): labelling Cannot Determine instead of forcing a cause is that idea
