---
name: "Cheap baselines kept many constraints through compression"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: type-memory-by-distortion-tolerance, as: evidence-}
---
Type-blind facility-location selection kept 0.9926 of constraints at ratio 0.5 but 0.4339 at 0.1. A token compressor plus regex re-insertion of lost constraints kept 0.825, 0.647 and 0.598 at ratios 0.5, 0.25 and 0.1, against 0.547, 0.178 and 0.018 alone.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/mars_baseline.json (n = 30) and results/strawman_safety_aware.json (n = 20); single runs; lexical constraint metric
- conflicts with: type-aware-compaction-recall-by-ratio

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as evidence-
- 2026-11-18 f-b154: conflicts-with line (verifier b154, log 20537): its type-blind 0.9926 at ratio 0.5 conflicts with the 0.53 the paper gives for the best type-blind compactor at 50%; statement unchanged
