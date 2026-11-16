---
name: Pick a change by how the deployed agent does with it
aliases: [evaluator-executor mismatch, matched selection]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: record-harness-version, type: overlaps, why: "shared: a result belongs to one model plus harness; differs: this is about who picks a change, not how results are recorded and compared"}
  - {to: grade-by-world-evidence, type: supports, why: running the change is the world evidence; a judge reading the log is a report}
---
A change's value, such as a repair or prompt edit, belongs to the agent that will run it: model, prompt, history handling and decoding. Choose changes by that agent's own runs, not a stronger model, replay or judge.

## Implementations
- notes/items/arxiv-org-abs-2610-38610.md: matched selection picks single-step repairs for failed runs from the deployed 7-8B agent's own rollouts; greedy replay, a 14B model and a log-reading judge each lose value against it
- notes/items/arxiv-org-abs-2610-38610.md: output of a log-reading proposer or judge is only a candidate, verified by running it with the deployed agent (unmeasured)
- bound: notes/items/arxiv-org-abs-2610-38610.md: 7-8B open models in text games with single-step repairs; whether frontier coding agents show the same reversals is untested
- notes/items/arxiv-org-abs-2608-13867.md: do not lower temperature to cut evaluation variance: it changes the system being measured (unmeasured)
- notes/items/gh-rsi-gear-gear.md: a strong meta agent proposes harness edits from failed trajectories, and each candidate is scored by runs of the cheaper task agent it is for (unmeasured)

## History
- 2026-11-16 b11: created from Repairs for Whom; partial overlap with record-harness-version
- 2026-11-16 f-b11: running-beats-reading-the-log (evidence+) attached (verifier b11); statement unchanged
- 2026-11-16 b16: scaffold-cost-depends-on-model (evidence+) attached from SWE-Effi; statement unchanged
- 2026-11-16 b18: refined with Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 f-b19: prompt-compression-gain-model-specific detached (verifier b19: each model family ran its own optimization, so the source never applies one change to several models); statement unchanged
- 2026-11-16 b21: paired-replay-every-pair-wins (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b23: refined with Gear; statement unchanged
- 2026-11-16 b25: few-shot-method-split-by-model (evidence+) attached from TDD-Bench Verified; statement unchanged
- 2026-11-16 b28: shadow-runs-on-live-sample (technique) attached; statement unchanged
