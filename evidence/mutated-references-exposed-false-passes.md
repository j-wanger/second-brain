---
name: Corrupting reference solutions exposed hundreds of grader false passes
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Corrupting verified reference solutions and scoring them found 527 passing mutants; hardening added 310 constraints, and 240 mutants still passed the final scorer, each with a recorded adjudication. Auditing failures cannot find false passes.

## Sources
- notes/items/neurips-cc-virtual-2026-172887.md: an 800-scenario tool-agent benchmark; abstract only, full text not read

## History
- 2026-11-16 b24: created from Red-Teaming the Grader
