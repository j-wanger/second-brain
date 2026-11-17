---
name: Flag over-modification by edit size against a reference patch
kind: technique
attached_to:
  - {to: flag-unrequested-changes, as: technique}
---
Count lines added, deleted, total edits and net size change in the agent's patch and compare them with a reference patch, as a cheap deterministic over-modification signal.

## Sources
- notes/items/arxiv-org-abs-2410-12468.md: the note reports these separated agents clearly where SonarQube did not

## History
- 2026-11-17 b74: created from the SWE-bench Verified patch audit
