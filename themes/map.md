---
name: Map of the disciplines
status: proposed
---
Which theme owns which decision, how colliding advice resolves, and what no theme covers yet.

## The lens: attention by cost of error
Attention follows the cost of being wrong: checks, hard limits and human review where mistakes are irreversible or silent; a default for cheap, reversible choices. Policy: an action's cost level decides its controls. Irreversible actions, classed by a rule outside the agent, need consent naming the step and an out-of-reach guard; compounding ones an independent, re-measured check; reversible ones a default and measured outcome [[controls-follow-cost-level]].
- **Irreversible.** Guard the action beforehand, out of the actor's reach [[guard-the-boundary-out-of-reach]]; snapshot before discarding work [[snapshot-before-destructive-action]]; prefer reversible scaffold edits to weight edits [[improve-scaffold-before-weights]].
- **Silent.** No failure may be silent [[no-silent-failure]]. A guard that cannot check blocks [[guard-fails-closed]]; a stall detector's silence proves nothing [[stall-detector-outside-the-loop]]; a checker is measured by how often it passes wrong work [[independent-verifier]]; an acceptance gate can delete a safeguard unseen [[gates-erode-redundant-safeguards]]; a poisoned write to reloaded state acts later [[agent-writable-state-is-attack-surface]].
- **Direction of error.** An approximate check errs toward its cheaper mistake [[approximate-toward-the-cheap-error]].
- **Human attention is scarce.** Approvers stop reading, so hold a fixed boundary [[fixed-boundary-over-approvals]] and send people the anomalies [[review-only-the-anomalies]].

## Who owns what
Ownership follows the theme definitions; "(map)" marks a choice where they are silent. On payload, memory supplies candidates, harness carries handoffs, context decides the window.

|Theme|Decisions it owns|Hands to|
|---|---|---|
|context-engineering|The final window: what loads or is fetched, how retrieved items and tool text enter, reduction at entry, in-run compaction or reset, retry diagnosis, asking|memory: what outlives the run; harness: which tools exist|
|agent-memory|The durable store: what to keep, its form, recall candidates, currency, retirement, provenance, single lessons|context: what enters the window; improving: lessons with independent support|
|harness-engineering|The loop: work mode, delegating only work checkable at its cost level [[choose-the-work-mode]]; code or model, tool set, compute, budget sizes, retry or continue, splitting, handoff, supervision; recovery after a guard blocks, within boundaries' guard rule|context: model-facing tool text; boundaries: who holds limits|
|evaluation|Measurement validity: ground truth, holdouts, leakage, noise, reporting, cost, attribution|verification, improving: measurement rules|
|verification|Whether one piece of work is right: done contract, checker, evidence, verdicts, checker calibration, routine human review|boundaries: consent for dangerous actions|
|agent-boundaries|Unbypassable authority: where limits live, permissions, consent, isolation, untrusted input, writes to own steering, secrets|harness: limit sizes and recovery; verification: what a gate checks|
|improving-the-harness|Changing the system: real-use failures captured automatically, a second independent one earning a trial [[close-the-production-loop]]; search, acceptance, staged rollout, retiring scaffolding, training data, shared fixes|evaluation: measurement; boundaries: what the optimizer may not edit (map)|

Other overlaps:
- **Tools.** Model-facing text is context [[tool-interface-is-context]]; the tool set is harness [[consolidate-tools-by-task]].
- **Measurement.** Evaluation owns validity, including when repeats stop [[stop-repeats-on-the-decision]]; verification calibrates its own checker [[measure-checker-on-a-panel]] [[remeasure-checker-on-change]]; improving owns acceptance, reusing the noise rule [[regularize-search-moves]].
- **Enforcement.** Boundaries owns where a limit lives [[limits-outside-the-agent]]; harness sizes it [[size-the-step-cap]] and checks configuration [[check-agent-config-in-code]].
- **Failure to lesson.** In-run diagnosis is context [[verbal-reflection-on-failure]]; one stored note is memory; a shared fix is improving [[fix-the-class-at-a-shared-point]].

## Cross-theme conflicts
**Memory note (2026-11-26):** agent-memory decisions 1 to 8 govern memory clauses here (sources versus truth, task-fit forms, candidates not instructions).

1. **Clear or keep history.** Resolved by context-engineering/7 and harness-engineering/4: within a hard cap, recovery follows evidence of what happened and what remains valid [[spend-before-the-run]]; a note-based context reset, keeping the environment, is one option for diagnosed fixation [[reset-context-to-break-fixation]] [[persist-state-before-context-loss]]. Open: when each pays; the continuation evidence never tested restart with new context [[continuation-dominates-restart]].
2. **Raw or reduced material.** Resolved: record and delivery are separate. Derived items point back to their source [[derived-knowledge-checkable-against-origin]]; handoffs carry what the receiving role needs [[share-full-traces-between-agents]]. Under agent-memory/4 and context-engineering/7, context may take task-fit forms or compact proportionately, keeping sources and recovery paths; older stricter rules are conditional [[model-history-changed-only-where-content-enters]] [[reduce-bulky-input-before-the-model-reads-it]] [[raw-value-summary-key]]. Open: how much reduction a handoff tolerates; lossy reducers caused confident errors [[lossy-reducer-confident-errors]], a summary a false approval [[false-approval-in-summary-drove-actions]].
3. **Prescribe the work or not.** Resolved by harness-engineering/3: the simplest workflow that meets the task, keeping required controls [[dont-prescribe-the-investigation]]; verification's requirements fill that checking clause: done agreed before work [[agree-done-before-work]], advice checked where it applies [[enforce-advice-at-action-points]]. Exception: give passing steps where a done signal invites cheating [[green-steps-or-the-agent-cheats]]. An idea relating the two would decide it. Open: when added structure beats a minimal loop [[one-unit-per-fresh-session]] [[minimal-ml-harness-matched-elaborate]] [[minimal-agent-trails-on-swe-bench]].
4. **Factual memory or learned steering.** Partly resolved (map): three kinds, three admission rules. Facts go to memory [[learned-context-states-facts-not-advice]]; routines and tools too [[induce-routines-from-successes]]; steering text goes through improvement's acceptance [[select-changes-with-the-deployed-agent]]. If the agent writes it, boundaries decides whether it may [[agent-writable-state-is-attack-surface]]; improving still decides acceptance. Open: no idea says these are separate stores. A trial admitting one lesson both ways, scored on unseen siblings [[lesson-states-the-class-not-the-case]], would decide.
5. **Anomaly-only review or consent.** Resolved (map), from ownership: boundaries win. Anomaly review covers cheap, similar changes [[review-only-the-anomalies]], inside granted authority (map). A dangerous action, however routine, keeps its out-of-reach guard [[guard-the-boundary-out-of-reach]] and needs consent naming the dangerous step [[consent-names-the-dangerous-step]]; widening authority is approved outside the agent [[agent-drafts-own-boundary-change]]. An approval is oversight only when tested [[approval-counts-as-oversight-only-when-tested]]. An idea ranking the two would decide it.

## Not yet covered
- **Abandoned work.** Failure signals are rework, escaped defects and acting against a signed-off rule [[close-the-production-loop]]; none says how abandoned work reorders priorities.
- **Budget and asking.** No idea maps cost level to budget, or a wrong guess's cost to asking. Nearest: [[budget-risk-factors-per-task]].

## History
- 2026-11-19 m1: written (v3)
- 2026-11-19 m2: fixes from the independent check (choices labelled as the map's)
- 2026-11-21 m3: cost-of-error policy, work-mode choice and production loop now covered by proposed ideas
- 2026-11-26: memory note added and three superseded memory clauses (one case only a note, the raw record authoritative, environment-checkable facts only) shortened or removed to defer to the owner-approved agent-memory decisions 1 to 8 (sources/owner/2026-11-26-walkthrough-agent-memory-*.md); the rest of the map, its status and the recorded map decisions are unchanged.
- 2026-11-26 (harness-engineering closeout candidate, for review): payload line, harness ownership row and conflicts 1 to 3 aligned with the owner-approved harness-engineering decisions 3, 4, 7 and 11, context-engineering/7 and agent-memory/4 (review/harness-engineering-closeout-map-theme-2026-11-26.json); the older raw-return and no-history-rewrite rules are marked conditional under those decisions, and raw-value-summary-key keeps its signed record unchanged; verification and improvement clauses unchanged.
