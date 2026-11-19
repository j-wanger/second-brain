---
name: A pattern audit for evaluation awareness missed an aware seed
kind: finding
attached_to:
  - {to: audit-traces-for-escape-and-awareness, as: evidence-}
---
In one fleet of self-evolving harness runs, a seed quarantined as aware matched none of the awareness audit's patterns; a person reading its notes caught it. A clean audit means no evidence found, not that the agent was unaware.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/measure/audit.py comment; one observed miss in one fleet, recall not otherwise measured

## History
- 2026-11-19 f-lens-xf: created (blind recheck 2026-11-19, exp-verifier-lens-cross-family, b150 log 20004): the observed miss sat on the technique's Sources line; a finding about how well the technique works gets its own file (owner ruling 2026-11-17)
