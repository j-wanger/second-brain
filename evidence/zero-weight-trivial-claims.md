---
name: Give no credit to claims that restate what was given
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Score claims by what they add: give zero weight to duplicates, restatements of facts the model was shown, echoes of tool output and already-known facts, and require a minimum verified weight, since all-claims-verified is gameable with trivial claims.

## Sources
- notes/items/gh-2akouwu-reverify.md: verifier.py summarize and base_weight; the rarity and entropy weights are hand-tuned with no recorded calibration
- sources/repos/2akouwu__reverify.md: second reverify note; grounded needs nothing refuted and verified weight at least min_information, default 1.0

## History
- 2026-11-16 b44: created from the reverify repo; a run with only trivial verified claims passes every refutation check, so the substantive claim is the headline
- 2026-11-17 b86: Sources line from a second reverify note
