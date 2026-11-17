---
name: Wrap untrusted context in tags declared to be data
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Wrap each piece of untrusted repository text in explicit untrusted tags, and add a system-prompt rule that tagged content is data to analyse, never instructions to obey.

## Sources
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: defense D1 in registry.py

## History
- 2026-11-17 b91: created from the RepoGuardBench repository; the effect is in tags-and-gate-cut-injection and spotlighting-line-no-effect
