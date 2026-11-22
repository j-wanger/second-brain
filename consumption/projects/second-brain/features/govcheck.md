---
type: feature
name: "Consolidation checked against features that cite ideas"
project: second-brain
status: built
implemented_in: ["scripts/govcheck.py"]
governed_by:
  - {concept: selective-repair, status: met, how: "Beside the verifiers' removal side, govcheck scores the keep side: every idea a consumer feature cites must stay or move into an idea the same feature cites, and lists each one lost.", check: "./sb govcheck"}
  - {concept: union-of-checkers-catches-more, status: met, how: "One project's features are mapped twice, independently, and the union is the required set; mapper agreement (Jaccard) is printed: 0.33 on second-brain, 0.57 on nana-pi, so each mapper missed about half of what the other cited (run-consolidation-govcheck; no ground truth for which citations are right).", check: "./sb govcheck"}
  - {concept: label-independent-of-compared-systems, status: partial, how: "The required set comes from features, not from the consolidation proposals; but these second-brain features were stale and written by the same orchestrator.", check: "none"}
---
Before a governing-level consolidation is applied, code checks which ideas cited by any consumer feature would be lost or moved into an idea that feature does not cite.

## Gaps
- label-independent-of-compared-systems: the feature citations it relies on are few, partly stale, and not written by the owner.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r3: updated from today's runs and process changes (union-of-checkers-catches-more cites mapper agreement from run-consolidation-govcheck; status unchanged)
- 2026-11-22 r: re-checked against counter-evidence cross-family-verifier-pair-added-0-012 and lens-verifier-caught-3-of-4-escaped-plants: both concern verifier runs on plants, not two mappers of features; met stands
