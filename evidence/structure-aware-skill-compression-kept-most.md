---
name: Structure-aware skill compression kept more task score than token-level cuts
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
---
At the same token budget on 50 skills, structure-aware compression retained 0.949 of the original score, against 0.918 for direct LLM compression, 0.845 for truncation, 0.820 for LLMLingua and 0.750 for random sentence removal.

## Sources
- sources/repos/zealgoswami-lab__skillreducer.md: SkillReducer paper table restated in docs, not reproduced by this independent reimplementation; 3-5 tasks per skill

## History
- 2026-11-18 b165: created from the skillreducer reimplementation repo study
