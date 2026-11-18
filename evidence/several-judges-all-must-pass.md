---
name: Several judges grade one run; all must pass
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run deterministic gates first; a failed gate fails the case and skips every judge. Each model judge then starts a fresh session from the original transcript, keeps its own verdict, and the case passes only if every judge passes.

## Sources
- sources/repos/alibaba__skill-up.md: multi-judge design doc and aggregation.go; error or skip outranks fail

## History
- 2026-11-17 b112: created from the skill-up repo study
