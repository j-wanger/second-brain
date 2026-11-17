---
name: Code rules block; the model judge only alerts
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Let deterministic rule checks block a reply; a model judge for what they miss never blocks, alerting only above a confidence threshold, under a daily cost cap, a per-rule rate limit (24h) and a rolling alert cap of 3.

## Sources
- sources/repos/YujunZhou__tellonce.md: lib/verify_retry_shadow.py beside lib/deterministic_block.py; unmeasured

## History
- 2026-11-17 b109: created from the tellonce repo study
