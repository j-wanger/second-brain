---
name: "Rules phrased as facts escaped form-based classifiers"
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence-}
  - {to: type-memory-by-distortion-tolerance, as: evidence-}
---
On 50 rules in several phrasings, declarative recall was 0.0 for a regex classifier, 0.62 for a small model and 0.52 for a cascade; a prompt rating how unsafe removing the item would be reached 0.9.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/adversarial_classifier.json and results/safety_margin.json; recall only, no false-positive rate for the rating prompt, 0.8879 s per item

## History
- 2026-11-18 b154: created from the knowledge-triage repo study; the rule-based baseline failed where wording, not form, carried the rule
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as evidence-
