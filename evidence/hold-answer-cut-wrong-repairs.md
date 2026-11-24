---
name: "Letting a repair model answer HOLD cut its wrong repairs"
kind: finding
attached_to:
  - {to: abstain-when-unsupported, as: evidence+}
---
After a repair model could answer HOLD, with some cases held before the model, the default model went from a wrong cell in 8 of 198 repairs (4.0%) to 3/165 (1.8%) on the same cases and 0/99 held-out.

## Sources
- sources/repos/garrytan__gbrain.md: evals/fence-repair-tier3/README.md; several changes bundled in one round and denominators differ; not a single-variable ablation

## History
- 2026-11-23 b177: created from gbrain note item 45 (measurement lens)
