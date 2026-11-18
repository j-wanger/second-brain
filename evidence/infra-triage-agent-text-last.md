---
name: Classify a failed trial as infrastructure from typed fields before agent-written text
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Classify each failed trial in order: typed infrastructure or verifier error first, then completion, then terminal subtype, and error text the agent can influence last, so an agent cannot narrate its own failure out of the reward mean.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/analysis/validity.py and docs/conventions/validity-triage.md; infrastructure casualties leave the mean and the report gate blocks until they are re-run (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
