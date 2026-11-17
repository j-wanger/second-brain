---
name: Grade writing the expected output from the spec as its own skill
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Give the model the specification and a test input, never a solution, have it write the assertion with the expected output, and grade that oracle skill separately from choosing inputs.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench's test output prediction scenario; it grades the parsed assert with eval(), which the note would replace with a fixed parser

## History
- 2026-11-17 b77: created from LiveCodeBench
