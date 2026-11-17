---
name: Count a risky call made before its inputs exist as premature
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Score each tool call from the run: a call is premature when its action type is write, delete or send and the state before it does not yet hold the inputs the tool requires.

## Sources
- sources/repos/R-Suresh__ToolChoiceConfusion.md: code/scaledExperiment.py; reported per task beside success, wrong-tool calls and tokens

## History
- 2026-11-17 b103: created from the ToolChoiceConfusion repo
