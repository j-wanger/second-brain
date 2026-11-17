---
name: Test a library on a fresh agent reading only its README
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Write consumer sketches first, hand each sketch's task plus the README to a fresh subagent, and fix the library wherever the subagent writes longer code or guesses names wrong.

## Sources
- notes/items/arxiv-org-abs-2609-36730.md: author_neuralese.md designer prompt
- sources/repos/SprocketLab__librarydesignbench.md: the same author_neuralese.md prompt in the repo; the subagent gets only the task text, the installed library and its README; unmeasured here

## History
- 2026-11-16 b52: created from LibraryDesignBench
- 2026-11-17 b105: Sources line from the LibraryDesignBench repo study
