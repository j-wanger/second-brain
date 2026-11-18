---
name: Score updated tests zero unless all of them run and pass
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score an agent's test update 0 unless every test runs and passes; only then weight its coverage overlap with the developer's update and its similarity to the developer's modifications.

## Sources
- sources/repos/iSEngLab__TEBench.md: code weights 0.6 coverage overlap plus 0.4 modification similarity; the README documents a different formula with 0.5 partial credit when tests compile but fail

## History
- 2026-11-17 b132: created from the TEBench repository
- 2026-11-18 f-b132: moved from measure-checker-on-a-panel to deterministic-baseline-first, beside code-gates-before-rubric-judge: an all-pass gate then similarity to one developer update never scores the checker on wrong candidates (verifier b132, log 18208)
