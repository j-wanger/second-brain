---
name: Grade writing the expected output from the spec as its own skill
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: checker-sees-intent-not-code, as: technique}
---
Give the model the specification and a test input, never a solution, have it write the assertion with the expected output, and grade that oracle skill separately from choosing inputs.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench's test output prediction scenario; it grades the parsed assert with eval(), which the note would replace with a fixed parser

## History
- 2026-11-17 b77: created from LiveCodeBench
- 2026-11-19 b170: also attached to checker-sees-intent-not-code as technique (consolidation): the oracle writer gets the spec and an input, never the code, which carries out checker-sees-intent-not-code; grading that oracle skill also scores a test writer, so it stays on measure-checker-on-a-panel
