---
name: Raw trajectories stayed flat while a distilled playbook collapsed
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On AppWorld, verbatim successful trajectories stayed near the 44 baseline from K=1 to K=64 (138K tokens), while a 42K-token distilled playbook fell to 6; collapse came from distilled content, not volume.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: appworld raw-count analysis; gpt-5.4-mini, single-seed K curve, about 14pp Wilson CI per point; the playbook fell from 56 at N25 to 32 at N200, then 12 and 6 on replay

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
