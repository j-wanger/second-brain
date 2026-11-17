---
name: Evolved harness adapters beat the seed skill on OfficeQA by small margins
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 172 OfficeQA questions with one model, six harness-evolution methods scored 0.580 to 0.651, the seed skill 0.576 and no skill 0.541; ReHarness gained +5.8 points, 95% interval [−1.2, +13.4]; Harness² (0.651) and Continual Harness (0.634) were adaptation-time scores.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: Hermit OfficeQA table, GLM 5.3 Flash column; GEPA and SkillOpt means of four trainings, one pass each; ReHarness paired gain over the seed +5.8 points, 95% interval [−1.2, +13.4]

## History
- 2026-11-17 b96: created from the Hermit repo's OfficeQA results
- 2026-11-17 f-b96: verifier b96 (log 14024): restated; the top two scores are Harness² (adaptation-time) and Meta-Harness Adapter (held-out, stored in selected-adapter-fell-on-test), so the adaptation-time scores are now named; moved off improve-scaffold-before-weights (the table has no weight-edit arm) to small-gaps-need-intervals (one pass, gaps of a few points, an interval crossing zero)
- 2026-11-17 f-fix-b99: verifier fix-b99 (log 14750): the source's 0.541 no-skill baseline restored, dropped by the f-b96 rewrite; the adaptation-time scores' repeated numbers trimmed instead
- 2026-11-17 f-fix-b103: Harness² 0.651 and Continual Harness 0.634 restored beside their adaptation-time label, phrasing trimmed instead (verifier fix-b103, log 15301)
