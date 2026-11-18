---
name: Many failures in a gate's live eval were the gate's own bugs
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
A test gate's live eval across four agent harnesses passed 35 of 48 cells, then 46 of 48 after a fix pass; a greenfield task passed 29 of 48, with 8 failures the gate's bugs and 5 the model's setup.

## Sources
- sources/repos/keyboardsamurai__mutagate.md: docs/validation.md; a cell passes when either of 2 runs passes; greenfield ran once, verdicts not relabelled after triage; macOS only; measures compatibility, not effect against no gate

## History
- 2026-11-18 b135: created from the mutagate repo study
