---
name: Agents repeated wrong values planted in a skill and rarely flagged them
status: dropped
kind: finding
attached_to:
  - {to: pair-values-with-checkable-correlate, as: evidence+}
---
A plausible wrong value planted in a skill was repeated 94% of the time and one wrong by 64x still 85%; 3 of 93 adoptions flagged the conflict, and only values with an independent anchor resisted.

## Sources
- sources/repos/intel__dokimi.md: docs/skill-novelty-evidence.md; 20 atoms, 8 artifacts, 3 models, numeric values only; Wilson intervals narrower than atom-clustered ones would be

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-18 f-b132: dropped (verifier b132, log 18272): a rival finding for dokimi's planted-value result (85-94%), which experience-copying already holds from the same repository; experience-copying attached to pair-values-with-checkable-correlate as evidence+ instead
