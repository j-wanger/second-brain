---
name: Harness engineering
status: agreed
---
Let code do every step it can, and take answers code reads through typed tools. Give a capable model a small, task-shaped tool set and do not script its investigation. Size compute and step caps from the task, not defaults. Split work only where it separates, with one writer per change. Supervise from outside the loop, never from silence. When work fails, retry only on a diagnosed cause, keep the run's state, and freeze what was accepted.

## Strategy

### Code or a model call for each step
**Default:** where code can do a step, use code; build the rule-based version first, add a model call only if it beats that baseline, and let cheap code checks gate the paid model step [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. When code consumes an agent's answer, take it through a tool call with typed fields [[answers-code-reads-go-through-typed-tools]]. A write that must persist runs as a harness command, not a model tool call [[durable-writes-run-by-the-harness]]. Processes the agent operates live in files it can read [[keep-agent-operated-processes-as-code]]. Test the code that reads model output against real response shapes [[test-model-output-readers-with-real-shapes]].
**Why:** text formats drift and tool calls go missing silently; one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
**Changes when:** a step must classify input with no fixed form: there a rule-based baseline is no baseline, since rules phrased as facts escaped a regex classifier entirely while model calls caught most [[declarative-rules-escaped-form-classifiers]]. Typed answers and harness-run writes still hold.

### How much of the loop to prescribe, and the unit of work
**Default:** constrain what a capable model may touch and check what it returns, not its steps [[dont-prescribe-the-investigation]]; a minimal one-session harness matched elaborate ones [[minimal-ml-harness-matched-elaborate]]. Treat how much one call generates as a design choice to test, not a given [[generation-unit-size-matters]].
**Why:** fixed procedures and role agents can do worse than raw data and tools; a fixed verification harness found fewer planted defects than an agent driving the tools [[harness-delegation-found-fewer-defects]].
**Changes when:** work spans context windows or must be accepted piece by piece; then drive fresh sessions from an outside list of small units [[one-unit-per-fresh-session]] and freeze accepted stages. The open loop is not free: it trailed a heavier scaffold on one benchmark [[minimal-agent-trails-on-swe-bench]] and cost several times the tokens [[long-session-cost-six-times]].

### Which tools to offer
**Default:** a few tools, each matching a task, not one per endpoint [[consolidate-tools-by-task]]. Start with a shell for breadth and promote an action to a typed tool when the harness must gate, render, audit or parallelize it [[promote-actions-the-harness-must-see]]. Let the agent write and run a small program over its tools each turn, instead of one tool call per model turn [[agent-writes-programs-over-tools]]. How each tool reads to the model is context engineering's decision [[tool-interface-is-context]].
**Why:** overlapping tools distract, and an opaque command string gives the harness no action-specific hook to gate or audit.
**Changes when:** the model is strong: a large menu hurt a weak model, not a strong one [[tool-menu-hurt-weak-model-not-strong]], so consolidation matters less; never cut below the tools the task uses [[below-hot-set-tool-cuts-hurt]]. A stuck model is a timing case: a tool can hurt from step one yet help after repeated failures [[tool-exposure-timing]].

### How much compute, which model, what caps
**Default:** choose how to spend extra inference compute per task, by its difficulty for that model [[match-compute-to-difficulty]]; agents left alone keep one strategy whatever the task [[agents-keep-one-strategy]]. Measure coverage and selection apart [[coverage-then-selection]]. Move only mechanical decisions to cheaper models and keep judgment on the strongest tier [[cheapen-mechanics-not-judgment]] [[small-model-for-narrow-helpers]]. Set the step cap from the step counts successful runs need [[size-the-step-cap]], and put a clock limit beside any working-time limit [[working-time-limit-needs-clock-limit]]. While it works, the agent predicts bounds on its remaining cost and alerts when the task is unlikely to finish within budget [[agent-predicts-own-remaining-cost]]. Who holds the limits is agent boundaries' decision [[limits-outside-the-agent]].
**Why:** a cap below the need decides the result while looking like a capability failure [[low-turn-cap-collapsed-long-tasks]]; cheap reviewers missed planted defects [[cheap-tier-review-judgment-failed]].
**Changes when:** difficulty cannot be estimated for the task at hand, as on unseen benchmarks [[task-difficulty-predicted-coarsely]]: the store has no method for that case (see Tensions), and the agent's own estimate is not one [[agents-optimistic-about-own-budget]].

### Whether to split, and who writes
**Default:** add a sub-agent only when the work separates: large reads the caller does not need, parts with clear owners, alternatives with selection, or independent checking [[fan-out-only-for-separable-work]]. One agent changes the work; the others review, answer or gather [[single-writer-agents]]. Pass each agent the full trace of earlier actions, not a copied task [[share-full-traces-between-agents]], since rewritten or compressed handoffs deactivated blockers that passing the state directly kept [[ownership-deferral-deactivated-blockers]]. Parallel tasks get their own working copy [[agent-per-working-copy]], keep derived files uncommitted and check the merged result [[parallel-tasks-collide-in-shared-files]]. Copies of one model fail together, so roles add little diversity [[same-model-swarms-fail-together]].
**Why:** each action carries unstated choices; the largest share of failures between two agents came from a wrong model of the partner [[coordination-failure-causes]], and concurrent pull requests often conflict [[agent-prs-overlap-and-conflict]].
**Changes when:** agents act on live shared state: working copies and a clean merge do not settle it, since they conflict through what they read; writers must be coordinated on what each read, while an agent that only reads needs none [[concurrent-agents-conflict-through-reads]].

### How to supervise running work
**Default:** detect stalls from outside the loop they guard [[stall-detector-outside-the-loop]]; check pending work before closing a session [[turn-end-is-not-work-end]]; judge a process by pid plus start time [[judge-liveness-by-process-identity]] and ask which descendant holds its handles [[descendant-holds-the-handle]]. Check agent configuration in code [[check-agent-config-in-code]] and each setting by the behaviour it changes [[check-a-setting-by-its-effect]]. A marker another party sets shows only that its work started; code reports it, the agent judges completion [[third-party-marker-shows-start-only]]. Hold claims as expiring leases [[coordinate-for-agent-death]]. Push to the owner only when needed or ended [[notify-owner-only-when-needed-or-ended]].
**Why:** silence from a parked detector proves nothing; one plan mode advertised safety and blocked no writes [[approval-mode-did-not-block-writes]].
**Changes when:** the store names no condition that changes these defaults. Most rest on thin evidence; they hold because the failures they prevent are silent.

### When work fails: retry, continue or freeze
**Default:** a retry classifies the failure from evidence and checks the world has not moved [[retry-only-on-the-cause]]; it runs in a fresh, isolated process [[isolate-the-retry]], and failed outputs stay out of caches [[keep-failed-outputs-out-of-the-cache]]. A fresh process is not a cold task: within a hard cap, a live run continues or recovers with its state [[spend-before-the-run]] [[continuation-dominates-restart]]. In a pipeline, check each stage when it finishes and freeze it once accepted [[freeze-accepted-stages]] [[freezing-stages-beat-final-check]]; whether a stage is right is verification's decision, freezing it is this one. A stall can lack a hypothesis rather than information; an answer-free question can supply one [[steer-stalls-with-questions]].
**Why:** blind retries burned hours for zero output [[blind-retries-of-stalled-agent]]; a cold restart discards the exploration done.
**Changes when:** the model is weak or fixated: clearing history helped weak models [[fresh-start-helped-weak-models]]; resetting context from a written note is context engineering's call [[reset-context-to-break-fixation]].

## Where being wrong costs most
Spend checks on the silent failures first. Supervision ranks highest: a detector inside a parked loop reports health while commands never run [[silent-watchdog-commands-never-ran]], blind retries burn budget for nothing [[blind-retries-of-stalled-agent]], and a session closed at turn end loses pending work unseen [[pending-wakeup-lost-at-turn-end]]. Next is code reading model output and configuration: an unread field or a misspelt key leaves part of the harness unwired while runs look normal [[done-signal-never-read]] [[prompt-key-mismatch-hid-sections]]. Third is parallel writing, where overwrites and read conflicts pass a clean merge [[concurrent-agents-conflict-through-reads]]. Fourth, recovery that discards accepted work: a final-only check can recover nothing [[freezing-stages-beat-final-check]]. Fifth, a cap below the need, which silently leaves runs without a result [[verifier-runs-gave-no-verdict]] [[low-turn-cap-collapsed-long-tasks]].
Cheaper to get wrong: tool set size, generation unit, compute method and helper size for mechanical work. A wrong choice shows as a lower score or a higher bill and can be changed, so default and measure. Two exceptions fail silently: judgment moved to a cheap tier fails rarely and past pass/fail gates [[cheapen-mechanics-not-judgment]], and a prescribed verification procedure missed planted defects unseen [[harness-delegation-found-fewer-defects]].

## What to try next
Ordered by expected value: the cost ranking above, weighed with where the projects are exposed now.
1. Replace a reviewer verdict parsed from its last text line with a typed tool result, with prose-then-convert as a third arm [[answer-in-prose-then-convert]]; compare misread verdicts and review quality. If typed verdicts lose review quality and prose-then-convert does not, that arm becomes the default for verdicts [[answers-code-reads-go-through-typed-tools]] [[code-in-json-scored-lower]].
2. Park a guarded loop with the inside detector live and an outside detector beside it; record whether the inside one fires. Silence inside with detection outside confirms [[stall-detector-outside-the-loop]], which rests on one incident; an inside detector that fires weakens it.
3. Under one hard cap, compare continuation, cold restart and a reset from a written note, on strong and weak models. If restart or a note-reset wins on strong models, continuation stops being the default [[spend-before-the-run]] [[fresh-start-helped-weak-models]].
4. Vary parallel lanes and record queueing at the reviewer, verifier and merge repair. If lead time stops improving at the scarcest one's capacity, the cap follows it [[cap-parallel-agents-at-the-constraint]].
5. On long tasks, run one writer against lease-claimed parallel writers. If parallel writers finish faster at equal merged quality, [[single-writer-agents]] gains a long-task exception [[subagent-gains-only-on-longest-tasks]].

## Tensions and open questions
- Typed answers can lower answer quality: code in JSON scored lower and JSON mode skipped reasoning [[json-mode-skipped-reasoning]]; text drift was rare and repairable [[json-format-reask-rare]]. Which consumers need typed fields is open.
- When staging beats an open loop is undecided [[minimal-agent-trails-on-swe-bench]] [[one-unit-per-fresh-session]].
- Larger generation units and one unit per session pull opposite ways; callee-first ordering helped in one study and hurt in another [[refine-callees-before-callers]] [[own-earlier-code-order-hurt]].
- Restart with the stopped run's edits as an overlay raised resolve at a token cost [[overlay-restart-raised-resolve-at-token-cost]]; whether it beats continuation for fixed runs is open.
- Full traces can carry noise and hacks: a follow-up agent shown edit history overwrote more [[prior-edit-history-doubled-overwrites]], and hacks spread through what agents share [[hacks-spread-between-agents]]. What to pass a receiver serving a different request is unresolved.
- Parallel writers built a large system with lock-file claims [[parallel-writers-built-a-compiler]]; when they beat one writer is open.
- In one CI system most test failures lacked a usable symptom, so cause-based retry may often be unable to classify [[most-failures-lack-a-symptom]]; what a retry does then has no idea yet.
- Routers gained little over the best single model [[routers-small-gain-some-below-best-single]]; practical difficulty estimation is open.
- Additive edits to one file merged cleanly in one pilot [[additive-same-file-edits-merged-clean]]; how often shared bookkeeping files, rather than source, drive conflicts is open [[agent-pr-conflicts-mostly-source]].
- A task with no successful runs has no step cap from [[size-the-step-cap]].
- No idea says how to recover work a closed guard halts; an uncapped blocking guard looped [[uncapped-stop-guard-looped]].

## Where our projects stand
- **nana-pi** meets supervision well: the liveness watchdog retries only a stall or failed accept predicate, never workers, kills whole process groups and runs each attempt in a fresh session. Gaps: Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them; the lane lock is released by a bare pid. Seat-waking hooks meet turn-end-is-not-work-end; lane records are appended by code; setup and doctor check configuration in code. Lane worktrees meet single-writer-agents and agent-per-working-copy, but shared files are serialized only by seat text and the parallel cap is a fixed number. Session start warns of stale installs but runs on. Main gap: the reviewer's verdict is parsed from the last text line, not a typed tool call (trial 1).
- **second-brain** meets deterministic-baseline-first broadly: lint, fitcap, hub lists and consolidation are code, and workflow gates read schema-typed results. The agent sandbox checks settings by effect. Two-stage extraction meets fan-out-only-for-separable-work but is partial on full traces: resolvers get items and quotes, not the extractor's reading. Parallel lanes meet agent-per-working-copy, are partial on single-writer-agents (four resolvers write one store, a conscious trade) and on collisions (cross-lane duplicates go to a merge-repair agent), and have a gap on the parallel cap (trial 4). Workflow gates are partial on spend-before-the-run: a kept lane restarts cold (trial 3).

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/harness-engineering-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/harness-engineering-recheck.jsonl)
- 2026-11-19 t2: refreshed after b167-b170 (step cap from successful runs added under budgets; two findings against single writer; finding counts and mixed findings corrected for typed answers, prescription, compute, fan-out, programs over tools, small helpers, same-model and full traces; provider limits now has a finding)
- 2026-11-19 t2b: 8 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review
- 2026-11-18 p: signed off in the Atlas
- 2026-11-21 t3c: cites newly signed ideas (lint)
- 2026-11-21 p: signed off in the Atlas
