---
name: Score updated tests zero unless all of them run and pass
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score an agent's test update 0 unless every test runs and passes; only then weight its coverage overlap with the developer's update and its similarity to the developer's modifications.

## Sources
- sources/repos/iSEngLab__TEBench.md: code weights 0.6 coverage overlap plus 0.4 modification similarity; the README documents a different formula with 0.5 partial credit when tests compile but fail

## History
- 2026-11-17 b132: created from the TEBench repository
