---
name: A grader scores a no-op run as null, not zero
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
An outcome grader scores 1 only for one target-bound request with every required section, 0 for malformed, inconsistent or off-target output, and null when the run no-ops or its target is unknown, so no-op is not counted as failure.

## Sources
- sources/repos/githubnext__gh-cao.md: the operational-value grader script and dreaming README; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
