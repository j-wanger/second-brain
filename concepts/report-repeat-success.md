---
name: "Report repeat success where consistency matters"
aliases: [pass^k, consistency over trials, repeat success]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: small-gaps-need-intervals, type: overlaps, why: "shared: both need repeated runs of each task; differs: there repeats measure noise in a comparison, here repeat success on one task is the quantity reported"}
---
A mean success rate hides whether an agent solves the same task every time. Where consistent performance matters, report per-task variation or repeated success with retry costs, stating trial counts, shared state and dependence.

## Implementations

- notes/items/arxiv-org-abs-2406-12045.md: tau-bench grades end state deterministically so only model sampling varies, and reports pass^k for k from 1 to the trial count
- notes/items/arize-com-resources-agent-evals-from-traces.md: 75% success per attempt gives pass@10 near 100% but pass^10 near 5.6% if attempts were independent; real failures correlate, so the tutorial calls it intuition, not an estimator
- sources/repos/keyboardsamurai__mutagate.md: each live-eval cell runs twice and passes if either run passes (pass at 2, not repeat success)
- bound: sources/repos/alibaba__skill-up.md: a reused host workspace keeps setup, fixtures, installed skills and agent changes across cases, retries and iterations, so repeats there are not independent trials without a reset
- sources/repos/cryer__agent-eval.md: pass^k scoring counts a case passed only if every one of its k samples passed, so flaky behaviour fails the case (unmeasured)
- notes/items/arxiv-org-abs-2604-21505.md: same-model samples diverged on 14-28% of pairs, so one run per cell can flip a paired comparison; use repeated cells (inferred for newer models)
- sources/repos/mohsenhariri__scorio.md: returns repeat success as a vector over thresholds, from at least one success to all k, with no default scalar; any single number is an explicit weighting (unmeasured)
- sources/repos/ucr-riple__NITR.md: the case runner scores N runs per case as Pass@N (any run passed) and Stability (all N agree), keeping per-run reports (unmeasured)
- +3 more like these: notes/items/gh-alibaba-skill-up.md; sources/repos/kyy-logs__code-review-gate-skill.md; sources/repos/keyboardsamurai__mutagate.md
- notes/items/gh-alibaba-skill-up.md: skill-up samples each case N times and labels it flaky if more than one status appeared, its whole stability analysis, with no rate or test (unmeasured)
- sources/repos/kyy-logs__code-review-gate-skill.md: the skill regression protocol freezes the skill tree hash per run, judges hits against target checks rather than text similarity, asks 2 of 3 hits on key cases, and bans case-specific prompt additions (unmeasured)
- sources/repos/keyboardsamurai__mutagate.md: each live-eval cell runs twice and passes when either run passes, justified by the second run's anomalies feeding bug discovery (a pass at 2, not a repeat-success rate)

## History
- 2026-11-16 b13: created from tau-bench (partial overlap with small-gaps-need-intervals)
- 2026-11-16 b15: refined with Arize's agent-evals tutorial; statement unchanged
- 2026-11-16 b26: refined with Orchid; statement unchanged
- 2026-11-16 b43: evidence attached from the dynamic-concurrency study; statement unchanged
- 2026-11-17 b81: refined with Alibaba's skill-up; statement unchanged
- 2026-11-17 b95: mean-up-all-trials-down (evidence+) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b112: bound from the skill-up repo study; statement unchanged
- 2026-11-17 b120: refined with the agent-eval repo study; statement unchanged
- 2026-11-17 b120: gates-gain-grew-with-k (evidence+) attached from the Reason Less, Verify More code repo; statement unchanged
- 2026-11-18 b135: refined with the mutagate repo study; statement unchanged
- 2026-11-18 b136: refined with the code-review-gate-skill repo study; statement unchanged
- 2026-11-18 m-b135: trimmed after merging parallel lanes; same-round mutagate line shortened for the 250-word cap; statement unchanged
- 2026-11-18 b142: refined with the scorio repo study; signed-off statement unchanged
- 2026-11-18 b149: refined with the HAL harness repo study; statement unchanged
- 2026-11-18 f-b149: verifier b149 (log 19970): this repository's K-repeat consistency design is already on report-repeat-success through per-task-consistency-score; the earlier note on the same repository already holds this on the item, so one repository was cited twice; princeton-pli__hal-harness line removed; statement unchanged
- 2026-11-18 b155: leaderboard-pass4-far-below-pass1 (evidence+) attached from the tau-bench repo study; statement unchanged
- 2026-11-18 b161: refined with the NITR repo note; statement unchanged
- 2026-11-18 f-b136: kyy-logs__code-review-gate-skill line removed (verifier b136, log 18734): review-best-run-not-reproduced, evidence+ on this idea, already cites the same PROTOCOL.md
- 2026-11-18 f-m-b135: mutagate line restored to its b135 wording (verifier m-b135, log 19056): the merge repair had cut the stated rationale to fit the cap; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 p: owner accepted proposal report-repeat-success@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/6 (sources/owner/2026-11-27-walkthrough-evaluation-6-uncertainty-and-evidence.md; review/evaluation-6-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
