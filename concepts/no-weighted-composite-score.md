---
name: "Score per class, not one combined number"
aliases: [avoid weighted composite scores, per-competency scoring]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: score-each-demand, type: overlaps, why: "shared: one top-line number hides a part that got worse; differs: there the parts are demands inside one task"}
---
Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL folds accuracy, forgetting, transfer and efficiency into a weighted composite (the case to avoid)
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench scores four competencies separately so lookup strength cannot hide update weakness
- notes/items/arxiv-org-abs-2604-20006.md: Memora FAMA subtracts a stale-use penalty capped at its weight, so one stale probe among nine costs 0.1; the penalty still changed rankings, which a recall-only average hid
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench keeps Completeness and Proactivity apart; one model is 61.6 vs 43.1
- notes/items/testdesiderata-com.md: Beck's twelve test properties trade off against each other, so they are reported side by side, never as a weighted total (unmeasured)
- notes/items/gh-boyter-scc.md: a line counter puts test files in their own category by file pattern, so test and source lines report separately rather than as one count (unmeasured)
- notes/items/neurips-cc-virtual-2026-172912.md: a 0.55 check plus 0.45 judge blend hid which component moved; deterministic checks and judge are kept as separate gates (the case to avoid)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: grade new-behavior tests and earlier-held regression tests as separate counts, and code quality as its own axis, not folded into one number (unmeasured)

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 b1: refined with MemoryAgentBench; widened from "no weighted composites" to "score per class", since both are the same harm (aggregation hides effects)
- 2026-11-15 b2: refined with Memora; statement unchanged; a weighted penalty both reveals and dilutes the harm it measures
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; two scores of one run that rank models differently
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b5: overlaps relation to score-each-demand added (One Skill Too Many); statement unchanged
- 2026-11-16 b10: refined with Test Desiderata; statement unchanged
- 2026-11-16 b11: aggregate-hides-opposite-type-effects attached (MemDelta); statement unchanged
- 2026-11-16 b11: refined with the scc study; statement unchanged
- 2026-11-16 b12: refined with the persistent constraint compliance audit; saturated-check-carried-no-variance attached; statement unchanged
- 2026-11-16 b13: policy-ablation-differs-by-domain (tau-bench) and multi-agent-effect-ranges-by-task (agent-scaling study) attached; statement unchanged
- 2026-11-16 b14: pass-and-quality-moved-apart (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: refined with the SlopCodeBench post; statement unchanged
- 2026-11-16 b15: performance-profile-and-improvement-probability (technique) attached from Deep RL at the Edge of the Statistical Precipice; statement unchanged
