---
name: Loading a skill made models worse at rejecting a false premise
kind: finding
attached_to:
  - {to: abstain-when-unsupported, as: evidence+}
---
With the skill loaded, models resisted a false premise in the question less often: pooled 45 worse, 14 better, 103 unchanged across five models, all in the same direction.

## Sources
- sources/repos/intel__dokimi.md: docs/skill-novelty-evidence.md; no single model significant; the pooled sign test assumes independence the reused probes lack; LLM judge

## History
- 2026-11-17 b132: created from the dokimi repository
