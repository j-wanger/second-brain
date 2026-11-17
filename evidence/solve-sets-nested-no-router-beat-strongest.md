---
name: Weaker models' solves sat inside the strongest model's, and no router beat it
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence-}
---
On three coding-agent benchmarks, the tasks weaker models solved were largely a subset of the strongest model's (containment 0.941, 0.912, 0.773), and no learned router beat always picking the strongest; routing saved cost, not accuracy.

## Sources
- sources/repos/TransformerOptimus__superscout.md: SuperScout problem setup, replay over public per-task results of SWE-bench Verified, Multilingual and Pro; frontier-only pools still 0.90 to 0.93; "every observed gap fell within noise"

## History
- 2026-11-17 b107: created from the SuperScout repo study
