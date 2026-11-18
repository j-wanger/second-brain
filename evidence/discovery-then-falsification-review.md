---
name: Split review into a recall pass and a falsification pass
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
Run code review in two passes: a discovery pass owns recall and may over-report; a separate falsification pass must kill each candidate unless it re-derives input, call path and outcome from code it opened.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: .github/review-prompts, two model families (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
