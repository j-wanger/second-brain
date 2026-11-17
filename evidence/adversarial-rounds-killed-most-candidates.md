---
name: Adversarial review rounds killed most model-found bug candidates
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Adversarial rounds in fresh contexts killed about 79% of about 171 model-found bug candidates, 83% of 30 under the final protocol; the first stage killed about 63%, the second about 42% of survivors.

## Sources
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote Section 4; retrospective field study, no ablation, one operator, protocol changed mid-campaign; a kill rate counts discards, not whether each stage was needed; recall unmeasured

## History
- 2026-11-16 b51: created from Refute-or-Promote
