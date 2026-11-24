---
name: Restating constraints helped some models; per-turn warnings barely helped
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: memory-timing-schedule, as: evidence-}
---
Restatement checkpoints left violations nearly unchanged for Gemini Pro (25.0 to 25.0) and Llama (93.4 to 92.1) but lowered them for Qwen3-235B (55.4% to 36.0%) and Sonnet 4.6 (98.7% to 86.8%); a per-turn warning monitor helped one model of four.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench, ideation tasks; the monitor warns but cannot send work back
- conflicts with: one-restatement-helps-more-do-not
- conflicts with: restated-rule-recovered-then-fell-faster
- sources/repos/kruthof__driftbench.md: camera-ready dataset card, published judge arm only; re-elicitation lowered knows-but-violates for Qwen3-235B and Sonnet 4.6 and stayed near the pressure level for Llama and two Gemini models; CHANGELOG: monitored knows-but-violates 37/38, 33/37, 19/38 and 22/38 against 98.7%, 93.4%, 76.3% and 55.4% unmonitored, one repetition

## History
- 2026-11-16 b12: created from DriftBench
- 2026-11-16 b12: conflicts-with line added (instruction-survival compaction study)
- 2026-11-17 b84: conflicts-with line added (SEQUOR: a restated rule recovered to turn-1 levels)
- 2026-11-18 f-b136: Sources line from the DriftBench repo study and statement reworded (verifier b136, log 18694): the camera-ready per-model split shows checkpoints helped two models, so 'barely helped' no longer holds for all
- 2026-11-18 f-assess: attached to memory-timing-schedule as evidence- (assessment item 6): re-delivering the same constraints at checkpoints, a schedule change, left violations unchanged for two of four models, so a schedule change need not change the effect
- 2026-11-23 b179: DriftBench repo Sources line extended with the per-turn monitor counts from note item 9 (measurement lens); statement unchanged
