---
name: "Score the delivered state and keep intermediate harms"
aliases: [no OR across turns]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: grade-by-world-evidence, type: supports, why: "the world's end state is what the user gets"}
  - {to: independent-verifier, type: overlaps, why: "shared: credit only what still holds later; differs: that one also requires an evaluator the agents cannot edit"}
---
In a multi-turn run, judge what holds in the delivered result; an earlier pass does not show it works. Keep relevant intermediate obligations, regressions and harmful actions, which a later repair does not erase; ordinary revision is not failure.

## Implementations
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench merges checklist scores with an OR across turns (the case to avoid)
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench keeps each passed unit's tests active for the rest of the run, so later work that breaks it counts as a regression event
- notes/items/gh-metr-task-standard.md: a task may be scored by aggregating a score log of intermediate scores the agent can request any time, the route this idea warns about; the spec forbids defining both that and end scoring (unmeasured)
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone runs milestones in sequence on one persistent codebase, so each starts from the agent's own earlier work and its regressions count
- notes/items/anthropic-com-engineering-building-c-compiler.md: with no CI gate, new features kept breaking old ones until a gate came late (observed, no numbers)

## History
- 2026-11-15 b3: created from pi-Bench
- 2026-11-16 s2: hub review v2 applied (signed off): hub misleading-scores
- 2026-11-16 b13: refined with LoopsBench; loops-regress-passed-units (evidence+) and pass-set-diff (technique) attached; statement unchanged
- 2026-11-16 b14: evaluate-each-commit (technique) attached from Commit0; statement unchanged
- 2026-11-16 b14: regression-breakage-sinks-strict-pass (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b22: one-scoring-mode-per-task (technique) attached from the METR Task Standard; statement unchanged
- 2026-11-16 f-b22: one-scoring-mode-per-task (technique) detached; METR intermediate scoring kept as an Implementations line naming it the route the idea warns about (verifier b22, log 2746); statement unchanged
- 2026-11-16 b26: refined with SWE-Milestone; statement unchanged; sequential-milestones-score-far-lower and regressions-cap-long-runs (evidence+) attached
- 2026-11-16 b31: refined with the SkillsBench repo; statement unchanged
- 2026-11-16 b32: refined with the C compiler post; statement unchanged
- 2026-11-16 f-b31: SkillsBench line moved to grade-by-world-evidence (verifier b31, log 4099): 'test the result, not the process' is not end state against a check passed in any turn; statement unchanged
- 2026-11-16 b52: accepted-witnesses-become-regression-suite and regression-replay-kept-features attached from Gungnir; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- 2026-11-16 b54: good-edits-overwritten attached from TRAJEVAL; statement unchanged
- 2026-11-16 b65: overlaps relation to the new idea count-only-held-work; statement unchanged
- 2026-11-17 b98: refined with a second METR task-standard study; statement unchanged
- 2026-11-17 f-b98: the second METR task-standard line removed (verifier b98, log 14248): a duplicate of the gh-metr-task-standard line, and it read the standard's intermediate scoring as an instance; statement unchanged
- 2026-11-17 f-b113: overlaps relation to strict-pass-beside-final-pass, the reciprocal of its partial (verifier b113, log 15931); statement unchanged
- 2026-11-18 c: strict-pass-beside-final-pass demoted to technique strict-pass-beside-final-pass, attached here ('Report a strict per-step score beside it' is an extra diagnostic on top of 'in a multi-turn run, judge what holds at the end'; score-final-state still decides what is credited.)
- 2026-11-27 p: owner accepted proposal score-final-state@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
