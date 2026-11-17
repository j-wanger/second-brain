---
name: Screen generated tasks by shared 13-word runs with reference instructions
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Reject a generated task that shares any run of 13 consecutive lowercase word tokens with a reference benchmark instruction, after dropping lines that mention a canary; it does not catch paraphrased copies.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/autoenvscaling/checks.py and README.md

## History
- 2026-11-17 b95: created from the Reef repo study
