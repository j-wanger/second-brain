---
name: Identical error text across arms flags an infrastructure failure
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When auditing eval failures, cluster them by error text with paths, PIDs, timestamps and hashes stripped. A cluster spanning three or more arms, or most of one arm's failures on a milestone, is an infrastructure suspect.

## Sources
- sources/repos/DeepCommit-ai__SWE-Milestone.md: infra-failure-audit.md: agent failures are diverse, infrastructure failures identical

## History
- 2026-11-17 b91: created from the SWE-Milestone repository
