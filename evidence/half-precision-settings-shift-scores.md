---
name: Serving settings at half precision moved eval scores
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At half precision, batch size moved reasoning-model eval results by a few percentage points, and tensor parallelism changed them too; the authors report full precision as robust to these settings.

## Sources
- sources/repos/NovaSky-AI__SkyThought.md: skythought/evals/README.md; observational, no run counts or exact deltas given

## History
- 2026-11-17 b100: created from the SkyThought repo study
