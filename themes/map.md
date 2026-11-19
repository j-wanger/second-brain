---
name: Map of the disciplines
status: proposed
---
Which theme owns which decision, how colliding advice resolves, and what no theme covers yet.

## The lens: attention by cost of error
Attention follows the cost of being wrong: checks, hard limits and human review where mistakes are irreversible or silent; a default for cheap, reversible choices.
- **Irreversible.** Guard the action beforehand, out of the actor's reach [[guard-the-boundary-out-of-reach]]; snapshot before discarding work [[snapshot-before-destructive-action]]; prefer reversible scaffold edits to weight edits [[improve-scaffold-before-weights]].
- **Silent.** A guard that cannot check blocks [[guard-fails-closed]]; a stall detector's silence proves nothing [[stall-detector-outside-the-loop]]; a checker is measured by how often it passes wrong work [[independent-verifier]]; an acceptance gate can delete a safeguard unseen [[gates-erode-redundant-safeguards]]; a poisoned write to reloaded state acts later [[agent-writable-state-is-attack-surface]].
- **Direction of error.** An approximate check errs toward its cheaper mistake [[approximate-toward-the-cheap-error]].
- **Human attention is scarce.** Approvers stop reading, so hold a fixed boundary [[fixed-boundary-over-approvals]] and send people the anomalies [[review-only-the-anomalies]].

## Who owns what
Ownership follows the theme definitions; "(map)" marks a choice where they are silent. On payload, memory supplies candidates, harness transports traces, context decides the window.

|Theme|Decisions it owns|Hands to|
|---|---|---|
|context-engineering|The final window: what loads or is fetched, how retrieved items and tool text enter, reduction at entry, in-run compaction or reset, retry diagnosis, asking|memory: what outlives the run; harness: which tools exist|
|agent-memory|The durable store: what to keep, its form, recall candidates, currency, retirement, provenance, single lessons|context: what enters the window; improving: lessons with independent support|
|harness-engineering|The loop: code or model, tool set, compute, budget sizes, retry or continue, splitting, trace handoff, supervision; recovering work a closed guard halts (map)|context: model-facing tool text; boundaries: who holds limits|
|evaluation|Measurement validity: ground truth, holdouts, leakage, noise, reporting, cost, attribution|verification, improving: measurement rules|
|verification|Whether one piece of work is right: done contract, checker, evidence, verdicts, checker calibration, routine human review|boundaries: consent for dangerous actions|
|agent-boundaries|Unbypassable authority: where limits live, permissions, consent, isolation, untrusted input, writes to own steering, secrets|harness: limit sizes and recovery; verification: what a gate checks|
|improving-the-harness|Changing the system: search, acceptance, staged rollout, retiring scaffolding, training data, shared fixes|evaluation: measurement; boundaries: what the optimizer may not edit (map)|

Other overlaps:
- **Tools.** Model-facing text is context [[tool-interface-is-context]]; the tool set is harness [[consolidate-tools-by-task]].
- **Measurement.** Evaluation owns validity, including when repeats stop [[stop-repeats-on-the-decision]]; verification calibrates its own checker [[measure-checker-on-a-panel]] [[remeasure-checker-on-change]]; improving owns acceptance, reusing the noise rule [[regularize-search-moves]].
- **Enforcement.** Boundaries owns where a limit lives [[limits-outside-the-agent]]; harness sizes it [[size-the-step-cap]] and checks configuration [[check-agent-config-in-code]].
- **Failure to lesson.** In-run diagnosis is context [[verbal-reflection-on-failure]]; one stored note is memory; a shared fix is improving [[fix-the-class-at-a-shared-point]]. One case earns a note, independent cases a shared rule [[lesson-reach-needs-independent-cases]].

## Cross-theme conflicts
1. **Clear or keep history.** Partly resolved (map), by scope: a live run continues with its state, within a hard cap [[spend-before-the-run]]; on fixation past its use, reset only the context from a written note, keeping the environment [[reset-context-to-break-fixation]] [[persist-state-before-context-loss]]. Open: which wins on fixation; the continuation evidence never tested restart with new context [[continuation-dominates-restart]]. Note-reset against continuation, same cap, would settle it.
2. **Raw or reduced material.** Resolved: record and delivery are separate. The raw record is authoritative; derived items point back to it [[derived-knowledge-checkable-against-origin]]; handoffs pass full traces [[share-full-traces-between-agents]]. Context reduces only where content enters, never by rewriting seen history [[model-history-changed-only-where-content-enters]] [[reduce-bulky-input-before-the-model-reads-it]]. Open: how much reduction a handoff tolerates, and retrieval returning raw text [[raw-value-summary-key]] against reduction at entry; lossy reducers caused confident errors [[lossy-reducer-confident-errors]], a summary a false approval [[false-approval-in-summary-drove-actions]].
3. **Prescribe the work or not.** Resolved (map): constrain what the model touches and check what it returns, not its steps [[dont-prescribe-the-investigation]]; verification's requirements fill that checking clause: done agreed before work [[agree-done-before-work]], advice checked where it applies [[enforce-advice-at-action-points]]. Exception: give passing steps where a done signal invites cheating [[green-steps-or-the-agent-cheats]]. An idea relating the two would decide it. Open: when staging beats a minimal loop [[one-unit-per-fresh-session]] [[minimal-ml-harness-matched-elaborate]] [[minimal-agent-trails-on-swe-bench]].
4. **Factual memory or learned steering.** Partly resolved (map): three kinds, three admission rules. Environment-checkable facts go to memory [[learned-context-states-facts-not-advice]]; routines and verified tools too, tested against raw runs [[induce-routines-from-successes]]; steering text goes through improvement's acceptance [[select-changes-with-the-deployed-agent]]. If the agent writes it, boundaries decides whether it may [[agent-writable-state-is-attack-surface]]; improving still decides acceptance. Open: no idea says these are separate stores. A trial admitting one lesson both ways, scored on unseen siblings [[lesson-states-the-class-not-the-case]], would decide.
5. **Anomaly-only review or consent.** Resolved (map), from ownership: boundaries win. Anomaly review covers cheap, similar changes [[review-only-the-anomalies]], inside granted authority (map). A dangerous action, however routine, keeps its out-of-reach guard [[guard-the-boundary-out-of-reach]] and needs consent naming the dangerous step [[consent-names-the-dangerous-step]]; widening authority is approved outside the agent [[agent-drafts-own-boundary-change]]. An approval is oversight only when tested [[approval-counts-as-oversight-only-when-tested]]. An idea ranking the two would decide it.

## Not yet covered
- **Whether and where to use an agent.** Nearest: a model only if it beats a rule-based baseline [[deterministic-baseline-first]]; a wrong premise passes every review [[review-checks-correctness-not-need]]; an answer has value only before the person acts [[deliver-before-the-human-acts]]; split only separable work [[fan-out-only-for-separable-work]].
- **User-level success and the production loop.** Nearest: measure benefit by randomized timing, not impressions [[measure-tool-benefit-not-perceived]]; measure oversight from deployed traffic [[measure-oversight-in-deployment]]; stage changes live, guarded by corrections [[stage-harness-change-live]]; agents report their own failures [[agent-reports-its-own-failures]]. None says how corrections or abandoned work reorder priorities.
- **A cross-theme cost-of-error policy.** Per-theme ideas carry the lens; none maps reversibility, uncertainty and consequence to autonomy, checking effort, human involvement or budget. Nearest: [[budget-risk-factors-per-task]], [[block-only-high-risk-actions]].

## History
- 2026-11-19 m1: written (v3)
- 2026-11-19 m2: fixes from the independent check (choices labelled as the map's)
