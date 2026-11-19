---
name: A cross-model reviewer pair caught more than two same-model runs
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
At two matched calls, a fresh same-model reviewer plus a cross-model one found 85 of 150 planted errors (56.7%) against 64 (42.7%) for two same-model runs; overlap was 41.2% against 52-62% within one model.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: Section 5.2; run 1 only (Holm p=.006); the mixed pair did not significantly beat two cross-model reviews (+4.1pp)
- conflicts with: cross-family-verifier-pair-added-0-012

## History
- 2026-11-16 b65: created from the cross-model review paper
- 2026-11-18 b167: conflicts-with line added: an own run found a cross-family verifier pair only 0.012 above same-family pairs
