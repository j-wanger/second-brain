---
name: A CI failure a green review missed becomes a graded review case
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Freeze review passes into a local corpus replayed against captured gold, and add each CI failure that a green review missed, then fixed in the run, as a false-negative case.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes internal/eval and ci_miss.go
- sources/repos/kunchenguid__no-mistakes.md: internal/eval/ci_miss.go and the eval reference; collection runs after the outcome is reported, so it cannot change or fail the run (unmeasured)

## History
- 2026-11-16 b62: created, from the no-mistakes repo
- 2026-11-18 b136: Sources line added from the no-mistakes repo study
