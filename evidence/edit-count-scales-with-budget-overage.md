---
name: Budget the always-loaded surface and scale edits per run to the overage
status: dropped
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Budget the always-loaded surface, the memory file plus every skill description line, at 5,000 tokens estimated as bytes/4; allow 5 edits per run by default, rising one per 40 tokens of overage, capped at 20.

## Sources
- sources/repos/kunchenguid__backpass.md: src/proposal.js and README; the estimator is stated as harness-neutral (unmeasured)

## History
- 2026-11-18 b136: created from the backpass repo study
- 2026-11-18 f-b136: dropped (verifier b136, log 18714): deterministic-memory-validator already holds backpass's edit cap and token budget in code
