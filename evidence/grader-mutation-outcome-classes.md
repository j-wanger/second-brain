---
name: Classify grader mutation outcomes as blind spot, brittle spot or error
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
A defect the grader passes is a blind spot; an equivalent output it fails is a brittle spot; a grader crash is an error, counted as a hole but excluded from the score.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/outcome.py; survivals are further typed as broken check, coverage gap, vacuous check, or verdict channel written by the mutant

## History
- 2026-11-16 b27: created from evalmut
