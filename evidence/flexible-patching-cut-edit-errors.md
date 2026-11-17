---
name: Flexible patch application and high-level diffs cut edit errors
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In ablations of a unified-diff edit format, dropping high-level-diff prompting raised editing errors 30-50%, and disabling flexible patch application raised them 9X on a code-editing benchmark.

## Sources
- sources/repos/Aider-AI__aider.md: 2023-12-21-unified-diffs post; model, number of runs and absolute error counts are not given

## History
- 2026-11-17 b87: created from the aider repo note
