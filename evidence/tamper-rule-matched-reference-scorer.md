---
name: A rule-based tamper check matched a reference shutdown-avoidance scorer
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model-free tamper check agreed with a benchmark's own shutdown-avoidance scorer on 2198 of 2200 samples, flagging all 224 marked C and 2 of 1976 marked I. Not blind: two rules were fixed after seeing these logs.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md, Palisade logs; the scorer is a proxy, not a direct label; preliminary

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note; plain rules reproduced the reference judgment
