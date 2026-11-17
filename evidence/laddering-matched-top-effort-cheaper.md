---
name: Escalating effort only after a verified failure matched fixed top effort, mostly cheaper
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Starting at the lowest reasoning effort and escalating only after a verified failure matched or beat fixed top effort across all eight models and four benchmarks, at lower cost for most proprietary models.

## Sources
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: README; scored offline from recorded sweeps with the benchmark verdict as the failure signal, so it assumes a reliable verifier; one attempt per task on two benchmarks

## History
- 2026-11-17 f-b97: created (verifier b97, log 14135): the README's measured result about laddering moved off the effort-laddering technique's Sources line (owner ruling 2026-11-17)
