---
name: Replay a failed run from just before its flagged step
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Restore the environment to just before the step flagged as the first error, and prefix the prompt with the earlier actions, the error analysis and an instruction to continue with a corrected approach.

## Sources
- notes/items/arxiv-org-abs-2604-11641.md: CodeTracer replay/context_inject.py; the gain in Pass@1 on failed runs is shown only in a figure

## History
- 2026-11-16 b17: created from CodeTracer
