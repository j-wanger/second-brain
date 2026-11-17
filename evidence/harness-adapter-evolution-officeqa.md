---
name: Evolved harness adapters beat the seed skill on OfficeQA by small margins
kind: finding
attached_to:
  - {to: improve-scaffold-before-weights, as: evidence+}
---
On 172 OfficeQA test questions with one model, six harness-evolution methods scored 0.580 to 0.651 against 0.576 for the seed skill and 0.541 with none. The two top scores were taken during adaptation, not on a held-out split.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: Hermit OfficeQA table, GLM 5.3 Flash column; GEPA and SkillOpt means of four trainings, one pass each; ReHarness paired gain over the seed +5.8 points, 95% interval [−1.2, +13.4]

## History
- 2026-11-17 b96: created from the Hermit repo's OfficeQA results
