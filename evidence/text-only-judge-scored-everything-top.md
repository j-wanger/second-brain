---
name: A judge without the reference docs scored nearly everything top
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In one eval harness, an architecture-correctness judge with no access to the platform docs returned about 2/2 for everything, having nothing to disprove a claim with; grading that needs lookup moved to a tool-using agent judge.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: specs/010-agent-judge/spec.md

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
