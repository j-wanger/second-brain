# Harness engineering theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md (owner answer "agreed" on decision 1), for the opening's code-or-model clause, the code-or-model section's Default, Why and Changes when, and the opening of the second-brain project paragraph; sources/owner/2026-11-26-walkthrough-harness-engineering-2-model-output-contracts.md (owner answer "yes" on decision 2), for the opening's answer clause, the section's answer-contract and reader-testing sentences, trial 1, the typed-answer tension and the nana-pi verdict observation (marked as prior, not rechecked; no project rerun or code change); sources/owner/2026-11-26-walkthrough-harness-engineering-3-working-method.md (owner answer "Yes" on decision 3), for the opening's investigation clause and the loop-and-unit section's Default, Why and Changes when; sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md (owner answer "Yes" on decision 4), for the opening's failure clause, the when-work-fails section's Default, Why and Changes when, trial 3, two tensions and the second-brain cold-restart grade (marked as a prior assessment, not rechecked; the observation kept); sources/owner/2026-11-26-walkthrough-harness-engineering-5-tool-choices.md (owner answer "Agreed" on decision 5), for the opening's tool clause, the code-or-model section's process sentence and the tool section's Default, Why and Changes when; sources/owner/2026-11-26-walkthrough-harness-engineering-6-models-effort-and-limits.md (owner answer "Yes" on decision 6), for the opening's compute clause, the compute-model-caps section's Default, Why and Changes when, the no-successful-runs tension and the cheaper-to-get-wrong paragraph; sources/owner/2026-11-26-walkthrough-harness-engineering-7-delegation-and-writing.md (owner answer "Yes" on decision 7), for the opening's delegation clause, the split-and-write section's Default and Why, trial 5 and the nana-pi and second-brain delegation grades (marked as prior assessments, not rechecked), with the decisions 8 and 11 sentences marked pending; sources/owner/2026-11-26-walkthrough-harness-engineering-8-concurrent-work.md (owner answer "Agreed" on decision 8), for the split-and-write section's isolation sentence and Changes when, the supervision section's claims sentence (the rest of that section was then decision 10's, pending), trial 4 and the nana-pi and second-brain concurrency grades (marked as prior assessments, not rechecked); sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md (owner answer "Agreed" on decision 9), for the supervision section's owner-notification sentence; sources/owner/2026-11-26-walkthrough-harness-engineering-10-supervision-and-effects.md (owner answer "Yes" on decision 10), for the supervision section's identity, configuration, setting and marker sentences and Changes when, the guard-recovery tension and the nana-pi and second-brain supervision grades (marked as prior assessments, not rechecked); sources/owner/2026-11-26-walkthrough-harness-engineering-11-handoffs-and-continuation.md (owner answer "Yes" on decision 11), for the split-and-write section's successor sentence (earlier marked as decision 11's, pending) and the second-brain full-trace grade (marked as a prior assessment, not rechecked). Compared with themes/harness-engineering.md at 70910d48.

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:harness-engineering, state agreed, at 2026-11-22T02:37:51.500Z; statement SHA-256 7f3c278136e6f8b850b721847f06c3f59db588b4b353c7c806b54a1835db05aa, equal byte for byte to the theme body at 70910d48.
- Live copy: review/atlas-pulls/2026-11-26-4/state/theme:harness-engineering.json. Neither is edited, and no live acceptance is created.

## What changed in themes/harness-engineering.md
Only the lines below; every other line of the reading is unchanged. Status goes back to proposed, as ./sb batch pull sets it for text that differs from the signed record, until the Harness engineering theme closeout records the new text under the walkthrough recording authorization. ./sb propose is not used: it is not a full-theme path.

- Before:

      status: agreed

  After:

      status: proposed

- Before:

      Let code do every step it can, and take answers code reads through typed tools. Give a capable model a small, task-shaped tool set and do not script its investigation. Size compute and step caps from the task, not defaults. Split work only where it separates, with one writer per change. Supervise from outside the loop, never from silence. When work fails, retry only on a diagnosed cause, keep the run's state, and freeze what was accepted.

  After:

      Choose code or a model per step by need; give answers software acts on a validated contract. Give a capable model task-shaped tools, controlled on every route, and the simplest adequate workflow. Choose models, effort and limits by task, within authorized bounds. Delegate for a contribution worth its cost, with clear ownership of each change. Supervise from outside the loop, never from silence. When work fails, recover by what happened and what remains valid, within limits and authority.

- Before:

      **Default:** where code can do a step, use code; build the rule-based version first, add a model call only if it beats that baseline, and let cheap code checks gate the paid model step [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. When code consumes an agent's answer, take it through a tool call with typed fields [[answers-code-reads-go-through-typed-tools]]. A write that must persist runs as a harness command, not a model tool call [[durable-writes-run-by-the-harness]]. Processes the agent operates live in files it can read [[keep-agent-operated-processes-as-code]]. Test the code that reads model output against real response shapes [[test-model-output-readers-with-real-shapes]].
      **Why:** text formats drift and tool calls go missing silently; one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
      **Changes when:** a step must classify input with no fixed form: there a rule-based baseline is no baseline, since rules phrased as facts escaped a regex classifier entirely while model calls caught most [[declarative-rules-escaped-form-classifiers]]. Typed answers and harness-run writes still hold.

  After:

      **Default:** choose code or a model by what each step needs: code for clear rules it performs reliably, a model for needed capability or worthwhile benefit; compare simpler adequate methods in proportion, and let reliable cheap checks gate costly work without silently excluding legitimate work [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. Give an answer software acts on an explicit, validated contract, checking meaning, target and authority, and never treat a missing result as success [[answers-code-reads-go-through-typed-tools]]. The workflow ensures a required authorized write completes or is reported pending or failed, checking its real destination; a model may draft it or call the tool [[durable-writes-run-by-the-harness]]. Processes the agent operates are accessible through a suitable interface, files or a supported application [[keep-agent-operated-processes-as-code]]. Test the actual reader and its downstream path with faithful fixtures, recorded or constructed [[test-model-output-readers-with-real-shapes]].
      **Why:** choices are task-dependent and the evidence is bounded; optional tool calls went missing in anecdotes and small-model samples, and one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
      **Changes when:** representative checks show a method or filter missing required quality or legitimate work. Input form alone does not decide: rules phrased as facts escaped a regex classifier while model calls caught most, in a recall-only comparison [[declarative-rules-escaped-form-classifiers]].

- Before:

      **Default:** constrain what a capable model may touch and check what it returns, not its steps [[dont-prescribe-the-investigation]]; a minimal one-session harness matched elaborate ones [[minimal-ml-harness-matched-elaborate]]. Treat how much one call generates as a design choice to test, not a given [[generation-unit-size-matters]].
      **Why:** fixed procedures and role agents can do worse than raw data and tools; a fixed verification harness found fewer planted defects than an agent driving the tools [[harness-delegation-found-fewer-defects]].
      **Changes when:** work spans context windows or must be accepted piece by piece; then drive fresh sessions from an outside list of small units [[one-unit-per-fresh-session]] and freeze accepted stages. The open loop is not free: it trailed a heavier scaffold on one benchmark [[minimal-agent-trails-on-swe-bench]] and cost several times the tokens [[long-session-cost-six-times]].

  After:

      **Default:** choose the simplest workflow that meets the task: let a capable agent adapt where the route is unknown, add structure for a concrete reason, and keep dependencies, checks, authorization and acceptance enforced [[dont-prescribe-the-investigation]]; a minimal one-session harness matched elaborate ones in one author-run study [[minimal-ml-harness-matched-elaborate]]. Choose units of work and generation by the task, dependencies, checking and recovery [[generation-unit-size-matters]], and use a checked draft only where it helps.
      **Why:** structure helps or hurts by task: on one fixture with few runs, a fixed verification harness found fewer planted defects than an agent driving the tools [[harness-delegation-found-fewer-defects]].
      **Changes when:** results show a workflow missing requirements or costing more than it returns. Work spanning context windows may use an outside list of units [[one-unit-per-fresh-session]], with no fresh session automatic. The open loop is not free: it trailed a heavier scaffold on one benchmark [[minimal-agent-trails-on-swe-bench]] and cost several times the tokens [[long-session-cost-six-times]].

- Before:

      **Default:** a few tools, each matching a task, not one per endpoint [[consolidate-tools-by-task]]. Start with a shell for breadth and promote an action to a typed tool when the harness must gate, render, audit or parallelize it [[promote-actions-the-harness-must-see]]. Let the agent write and run a small program over its tools each turn, instead of one tool call per model turn [[agent-writes-programs-over-tools]]. How each tool reads to the model is context engineering's decision [[tool-interface-is-context]].
      **Why:** overlapping tools distract, and an opaque command string gives the harness no action-specific hook to gate or audit.
      **Changes when:** the model is strong: a large menu hurt a weak model, not a strong one [[tool-menu-hurt-weak-model-not-strong]], so consolidation matters less; never cut below the tools the task uses [[below-hot-set-tool-cuts-hurt]]. A stuck model is a timing case: a tool can hurt from step one yet help after repeated failures [[tool-exposure-timing]].

  After:

      **Default:** give the capabilities the work and role need with the least powerful suitable, task-shaped tools, keeping alternatives that serve different needs [[consolidate-tools-by-task]]. Check and control consequential actions and their targets outside the model on every route; a typed tool is one way, a controlled command line another [[promote-actions-the-harness-must-see]]. Let the agent script or batch tool calls when that helps, keeping inspection and authorization barriers, limits, stops and each call's failure [[agent-writes-programs-over-tools]]. How each tool reads to the model is context engineering's decision [[tool-interface-is-context]].
      **Why:** confusing duplicates can distract, and a name, request or command text alone does not establish permission; most tool evidence varies by model and task.
      **Changes when:** tests with the actual model show a tool set blocking work or a route bypassing a control. A large menu hurt a weak model, not a strong one, in one setup [[tool-menu-hurt-weak-model-not-strong]]; never cut below the tools the task uses [[below-hot-set-tool-cuts-hurt]]. Exposure timing is a choice: a tool can hurt from step one yet help after an event [[tool-exposure-timing]]; hiding a tool revokes no other route.

- Before:

      **Default:** choose how to spend extra inference compute per task, by its difficulty for that model [[match-compute-to-difficulty]]; agents left alone keep one strategy whatever the task [[agents-keep-one-strategy]]. Measure coverage and selection apart [[coverage-then-selection]]. Move only mechanical decisions to cheaper models and keep judgment on the strongest tier [[cheapen-mechanics-not-judgment]] [[small-model-for-narrow-helpers]]. Set the step cap from the step counts successful runs need [[size-the-step-cap]], and put a clock limit beside any working-time limit [[working-time-limit-needs-clock-limit]]. While it works, the agent predicts bounds on its remaining cost and alerts when the task is unlikely to finish within budget [[agent-predicts-own-remaining-cost]]. Who holds the limits is agent boundaries' decision [[limits-outside-the-agent]].
      **Why:** a cap below the need decides the result while looking like a capability failure [[low-turn-cap-collapsed-long-tasks]]; cheap reviewers missed planted defects [[cheap-tier-review-judgment-failed]].
      **Changes when:** difficulty cannot be estimated for the task at hand, as on unseen benchmarks [[task-difficulty-predicted-coarsely]]: the store has no method for that case (see Tensions), and the agent's own estimate is not one [[agents-optimistic-about-own-budget]].

  After:

      **Default:** choose models, effort and compute by task and role, using a fixed method or per-task choice by which earns its cost [[match-compute-to-difficulty]]; agents left alone keep one strategy whatever the task [[agents-keep-one-strategy]]. Select with checks available in real work, measuring coverage and selection apart [[coverage-then-selection]]. Size models per role and judge cheaper helpers by downstream results [[small-model-for-narrow-helpers]]. Fit the step cap to the task, learning from all runs [[size-the-step-cap]]; working time alone does not bound clock time [[working-time-limit-needs-clock-limit]]. The agent's cost forecast is planning information, not permission [[agent-predicts-own-remaining-cost]]. Protected limits stay outside the agent and change only through the authorized outside path [[limits-outside-the-agent]].
      **Why:** a cap below the need decides the result while looking like a capability failure [[low-turn-cap-collapsed-long-tasks]]; in small planted-case studies, cheap reviewers missed defects [[cheap-tier-review-judgment-failed]].
      **Changes when:** difficulty cannot be estimated [[task-difficulty-predicted-coarsely]]: use provisional defaults and bounded trials; the agent's own estimate is not proof of adequacy [[agents-optimistic-about-own-budget]].

- Before:

      **Default:** add a sub-agent only when the work separates: large reads the caller does not need, parts with clear owners, alternatives with selection, or independent checking [[fan-out-only-for-separable-work]]. One agent changes the work; the others review, answer or gather [[single-writer-agents]]. Pass each agent the full trace of earlier actions, not a copied task [[share-full-traces-between-agents]], since rewritten or compressed handoffs deactivated blockers that passing the state directly kept [[ownership-deferral-deactivated-blockers]]. Parallel tasks get their own working copy [[agent-per-working-copy]], keep derived files uncommitted and check the merged result [[parallel-tasks-collide-in-shared-files]]. Copies of one model fail together, so roles add little diversity [[same-model-swarms-fail-together]].
      **Why:** each action carries unstated choices; the largest share of failures between two agents came from a wrong model of the partner [[coordination-failure-causes]], and concurrent pull requests often conflict [[agent-prs-overlap-and-conflict]].
      **Changes when:** agents act on live shared state: working copies and a clean merge do not settle it, since they conflict through what they read; writers must be coordinated on what each read, while an agent that only reads needs none [[concurrent-agents-conflict-through-reads]].

  After:

      **Default:** delegate when another agent's concrete contribution is worth its coordination cost; task size alone does not decide [[fan-out-only-for-separable-work]]. Make responsibility for each change explicit: one active writer per shared part is a useful default, with clear handoffs and coordinated concurrent candidates [[single-writer-agents]]. Give each worker or successor the context and authority its role needs, keeping blockers' force; no full copy is mandatory [[share-full-traces-between-agents]] [[ownership-deferral-deactivated-blockers]]. Fit isolation to what is shared: working copies help independent changes [[agent-per-working-copy]], generated files are kept by need [[parallel-tasks-collide-in-shared-files]]; check combined results. Shared models or context can make agents fail together; different models do not guarantee independence [[same-model-swarms-fail-together]].
      **Why:** each action carries unstated choices; in small studies, the largest share of failures between two agents came from a wrong model of the partner [[coordination-failure-causes]], and concurrent pull requests often conflict [[agent-prs-overlap-and-conflict]].
      **Changes when:** agents act on live shared state: working copies and a clean merge do not settle it, since they conflict through what they read; coordinate writers on what each read; a reader may still need a current view [[concurrent-agents-conflict-through-reads]].

- Before:

      **Default:** detect stalls from outside the loop they guard [[stall-detector-outside-the-loop]]; check pending work before closing a session [[turn-end-is-not-work-end]]; judge a process by pid plus start time [[judge-liveness-by-process-identity]] and ask which descendant holds its handles [[descendant-holds-the-handle]]. Check agent configuration in code [[check-agent-config-in-code]] and each setting by the behaviour it changes [[check-a-setting-by-its-effect]]. A marker another party sets shows only that its work started; code reports it, the agent judges completion [[third-party-marker-shows-start-only]]. Hold claims as expiring leases [[coordinate-for-agent-death]]. Push to the owner only when needed or ended [[notify-owner-only-when-needed-or-ended]].

  After:

      **Default:** detect stalls from outside the loop they guard [[stall-detector-outside-the-loop]]; check pending work before closing a session [[turn-end-is-not-work-end]]; judge a process by its identity [[judge-liveness-by-process-identity]] and ask which descendant holds its handles [[descendant-holds-the-handle]]. Check configuration in code [[check-agent-config-in-code]] and consequential settings by their actual runtime effect [[check-a-setting-by-its-effect]]. Read another party's marker by its verified meaning and freshness, not alone as acceptance [[third-party-marker-shows-start-only]]. Keep ownership recoverable; expiry does not prove a worker stopped [[coordinate-for-agent-death]]. Keep unattended alerts for what warrants the owner's attention [[notify-owner-only-when-needed-or-ended]].

- Before:

      **Changes when:** the store names no condition that changes these defaults. Most rest on thin evidence; they hold because the failures they prevent are silent.

  After:

      **Changes when:** quiet can be healthy, unlike missing required signals, and a warm helper can earn its cost. Most rest on thin evidence; they hold because the failures they prevent are silent.

- Before:

      **Default:** a retry classifies the failure from evidence and checks the world has not moved [[retry-only-on-the-cause]]; it runs in a fresh, isolated process [[isolate-the-retry]], and failed outputs stay out of caches [[keep-failed-outputs-out-of-the-cache]]. A fresh process is not a cold task: within a hard cap, a live run continues or recovers with its state [[spend-before-the-run]] [[continuation-dominates-restart]]. In a pipeline, check each stage when it finishes and freeze it once accepted [[freeze-accepted-stages]] [[freezing-stages-beat-final-check]]; whether a stage is right is verification's decision, freezing it is this one. A stall can lack a hypothesis rather than information; an answer-free question can supply one [[steer-stalls-with-questions]].
      **Why:** blind retries burned hours for zero output [[blind-retries-of-stalled-agent]]; a cold restart discards the exploration done.
      **Changes when:** the model is weak or fixated: clearing history helped weak models [[fresh-start-helped-weak-models]]; resetting context from a written note is context engineering's call [[reset-context-to-break-fixation]].

  After:

      **Default:** keep the continuation state the work needs in durable records, and choose continuation, resume, reset or restart by what happened and what remains valid. Retry from evidence after rechecking the target, keeping an unknown cause unknown; a bounded, safe diagnostic retry may help [[retry-only-on-the-cause]]. Protect recovery records from the component that may crash, using a fresh or isolated process where needed [[isolate-the-retry]], and never reuse a failed output as a valid result [[keep-failed-outputs-out-of-the-cache]]. Within the limits, a live run need not be cold-restarted on a prediction [[spend-before-the-run]] [[continuation-dominates-restart]]. Keep accepted stages and reopen them when their inputs change [[freeze-accepted-stages]] [[freezing-stages-beat-final-check]]; whether a stage is right is verification's decision. Treat an unconfirmed action as an unknown outcome, and keep stops and authority across sessions and rebuilds. A stall can lack a hypothesis rather than information; an answer-free question can supply one [[steer-stalls-with-questions]].
      **Why:** in reported cases, blind retries burned hours for zero output [[blind-retries-of-stalled-agent]]; a cold restart can discard useful exploration, and an interrupted call may have succeeded externally.
      **Changes when:** recovery tests show lost progress, wrongly reused work or duplicate effects. Clearing history helped weak models [[fresh-start-helped-weak-models]]; a reset for a diagnosed fixation is context engineering's call [[reset-context-to-break-fixation]].

- Before:

      Cheaper to get wrong: tool set size, generation unit, compute method and helper size for mechanical work. A wrong choice shows as a lower score or a higher bill and can be changed, so default and measure. Two exceptions fail silently: judgment moved to a cheap tier fails rarely and past pass/fail gates [[cheapen-mechanics-not-judgment]], and a prescribed verification procedure missed planted defects unseen [[harness-delegation-found-fewer-defects]].

  After:

      Cheaper to get wrong: tool set size, generation unit, compute method and helper size for mechanical work, compared within the required controls. A wrong choice often shows as a lower score or a higher bill and can be changed, so start provisionally and measure. Two exceptions can fail silently: some cheaper review roles missed planted defects in small studies [[cheap-tier-review-judgment-failed]], and a prescribed verification procedure missed planted defects unseen [[harness-delegation-found-fewer-defects]].

- Before:

      1. Replace a reviewer verdict parsed from its last text line with a typed tool result, with prose-then-convert as a third arm [[answer-in-prose-then-convert]]; compare misread verdicts and review quality. If typed verdicts lose review quality and prose-then-convert does not, that arm becomes the default for verdicts [[answers-code-reads-go-through-typed-tools]] [[code-in-json-scored-lower]].

  After:

      1. Where useful, compare suitable contracts for a reviewer verdict now parsed from its last text line: an adequate existing grammar, a typed tool result, validated constrained text, or prose-then-convert [[answer-in-prose-then-convert]]; with required authority and guard boundaries held fixed, score misread verdicts, review quality and reliability, and total cost. The result picks among them; no extra call becomes the default automatically [[answers-code-reads-go-through-typed-tools]] [[code-in-json-scored-lower]].

- Before:

      3. Under one hard cap, compare continuation, cold restart and a reset from a written note, on strong and weak models. If restart or a note-reset wins on strong models, continuation stops being the default [[spend-before-the-run]] [[fresh-start-helped-weak-models]].
      4. Vary parallel lanes and record queueing at the reviewer, verifier and merge repair. If lead time stops improving at the scarcest one's capacity, the cap follows it [[cap-parallel-agents-at-the-constraint]].
      5. On long tasks, run one writer against lease-claimed parallel writers. If parallel writers finish faster at equal merged quality, [[single-writer-agents]] gains a long-task exception [[subagent-gains-only-on-longest-tasks]].

  After:

      3. Under one hard cap, compare continuation, cold restart and a reset from a written note, on strong and weak models, to inform which recovery fits which failure [[spend-before-the-run]] [[fresh-start-helped-weak-models]].
      4. Vary parallel lanes and record queueing at the reviewer, verifier and merge repair. If lead time stops improving at one stage's capacity, adjust the bound there [[cap-parallel-agents-at-the-constraint]].
      5. On long tasks, run one writer against lease-claimed parallel writers. If parallel writers finish faster at equal merged quality, coordinated concurrent writing earns its cost on long tasks [[single-writer-agents]] [[subagent-gains-only-on-longest-tasks]].

- Before:

      - Typed answers can lower answer quality: code in JSON scored lower and JSON mode skipped reasoning [[json-mode-skipped-reasoning]]; text drift was rare and repairable [[json-format-reask-rare]]. Which consumers need typed fields is open.

  After:

      - Format effects are task- and model-dependent: code in JSON scored lower and JSON mode skipped reasoning in some setups [[json-mode-skipped-reasoning]]; format re-asks were rare in one [[json-format-reask-rare]]. Which consumers need typed fields rather than validated text is open; a typed shape does not prove correct judgment.

- Before:

      - Larger generation units and one unit per session pull opposite ways; callee-first ordering helped in one study and hurt in another [[refine-callees-before-callers]] [[own-earlier-code-order-hurt]].

  After:

      - Callee-first ordering helped in one study and hurt in another, so order follows actual dependencies [[refine-callees-before-callers]] [[own-earlier-code-order-hurt]].

- Before:

      - In one CI system most test failures lacked a usable symptom, so cause-based retry may often be unable to classify [[most-failures-lack-a-symptom]]; what a retry does then has no idea yet.

  After:

      - In one CI system most test failures lacked a usable symptom, so cause-based retry may often be unable to classify [[most-failures-lack-a-symptom]]; a bounded diagnostic retry with the cause labelled unknown is allowed, but no idea yet says when it pays.

- Before:

      - A task with no successful runs has no step cap from [[size-the-step-cap]].
      - No idea says how to recover work a closed guard halts; an uncapped blocking guard looped [[uncapped-stop-guard-looped]].

  After:

      - A task with no successful runs gets a provisional step cap and bounded trials [[size-the-step-cap]].
      - Work a required guard halts recovers under agent boundaries' guard rule and decision 4, bounded and never bypassing the guard; an uncapped blocking guard looped [[uncapped-stop-guard-looped]].

- Before:

      - **nana-pi** meets supervision well: the liveness watchdog retries only a stall or failed accept predicate, never workers, kills whole process groups and runs each attempt in a fresh session. Gaps: Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them; the lane lock is released by a bare pid. Seat-waking hooks meet turn-end-is-not-work-end; lane records are appended by code; setup and doctor check configuration in code. Lane worktrees meet single-writer-agents and agent-per-working-copy, but shared files are serialized only by seat text and the parallel cap is a fixed number. Session start warns of stale installs but runs on. Main gap: the reviewer's verdict is parsed from the last text line, not a typed tool call (trial 1).
      - **second-brain** meets deterministic-baseline-first broadly: lint, fitcap, hub lists and consolidation are code, and workflow gates read schema-typed results. The agent sandbox checks settings by effect. Two-stage extraction meets fan-out-only-for-separable-work but is partial on full traces: resolvers get items and quotes, not the extractor's reading. Parallel lanes meet agent-per-working-copy, are partial on single-writer-agents (four resolvers write one store, a conscious trade) and on collisions (cross-lane duplicates go to a merge-repair agent), and have a gap on the parallel cap (trial 4). Workflow gates are partial on spend-before-the-run: a kept lane restarts cold (trial 3).

  After:

      - **nana-pi** met supervision well (a prior assessment, not rechecked against the revised decision 10): the liveness watchdog retries only a stall or failed accept predicate, never workers, kills whole process groups and runs each attempt in a fresh session. Gaps: Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them; the lane lock is released by a bare pid. Seat-waking hooks meet turn-end-is-not-work-end; lane records are appended by code; setup and doctor check configuration in code. Lane worktrees met single-writer-agents and agent-per-working-copy (a prior assessment, not rechecked against the revised decisions 7 and 8), but shared files are serialized only by seat text and the parallel cap is a fixed number. Session start warns of stale installs but runs on. A prior recorded observation, not rechecked against the revised decision 2: the reviewer's verdict was parsed from its last text line (trial 1).
      - **second-brain** (prior recorded observations, not rechecked against the revised decisions 1, 7, 8, 10 and 11): lint, fitcap, hub lists and consolidation are code, and workflow gates read schema-typed results. The agent sandbox checks settings by effect. Two-stage extraction meets fan-out-only-for-separable-work but is partial on full traces: resolvers get items and quotes, not the extractor's reading. Parallel lanes meet agent-per-working-copy, are partial on single-writer-agents (four resolvers write one store, a conscious trade) and on collisions (cross-lane duplicates go to a merge-repair agent), and have a gap on the parallel cap (trial 4). A prior assessment, not rechecked against the revised decision 4: workflow gates were partial on spend-before-the-run because a kept lane restarts cold (trial 3).

## Related decision changes
- harness-engineering/1 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- Inherited-policy conflict: the owner-agreed map/1 is stricter (its check (b) and its Default and Why require code wherever code can do the work); a minimal alignment of only its code-versus-model clauses is drafted in review/harness-engineering-1-idea-rewordings-2026-11-26.md, not applied, for exact review and an actual replacement of its agreed record and bundle at the theme closeout, with the old record preserved.
- The pending harness-engineering/3 and /4 cross-references in harness-engineering/1 do not import their unapproved prescriptions.
- Governing-idea flag: deterministic-baseline-first (direct signed record 2026-11-16T05:55:50.816Z) and durable-writes-run-by-the-harness (no direct record, not yet covered by any agreed bundle) still state the replaced blanket rules. Faithful rewordings are drafted in review/harness-engineering-1-idea-rewordings-2026-11-26.md, not filed or applied; at the theme closeout the signed idea goes through an owner-accepted rewording proposal and the other through a direct statement edit, before the decision bundle is recorded, with the historical records preserved.
- harness-engineering/2 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept. The verification/3 pointer to it still holds.
- Governing-idea flag for harness-engineering/2: answers-code-reads-go-through-typed-tools (direct signed record 2026-11-18T14:49:53.770Z) and assert-the-whole-assembled-prompt (no direct record, not yet covered by any agreed bundle) state replaced rules; test-model-output-readers-with-real-shapes and dry-run-without-the-model get clarifications; all four drafts accepted by the reviewer and queued for the closeout. Drafts in review/harness-engineering-2-idea-rewordings-2026-11-26.md, not filed or applied.
- The pending harness-engineering/4 and /5 cross-references in harness-engineering/2 do not import their unapproved prescriptions.
- harness-engineering/3 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- harness-engineering/4 replaced per its answer (principle, Default, Why, Changes when, check); its earlier harness-engineering/3 and context-engineering/7 cross-reference notes resolved and removed; audit open; question title kept.
- Governing-idea flag for harness-engineering/3: dont-prescribe-the-investigation and the loose seed-the-loop-with-a-draft (both no direct record, not yet covered by any agreed bundle) state replaced rules; drafts in review/harness-engineering-3-idea-rewordings-2026-11-26.md, not applied, for direct statement edits at the closeout. The signed generation-unit-size-matters is compatible and stays unchanged.
- Pending conflicts flagged in harness-engineering/4, not imported: harness-engineering/11 (verbatim predecessor turns and tool calls) and verification/5 (a reopened unit's fresh session carrying the failure).
- Governing-idea flag for harness-engineering/4: five unsigned ideas and the signed freeze-accepted-stages, retry-only-on-the-cause and spend-before-the-run get drafts in review/harness-engineering-4-idea-rewordings-2026-11-26.md, not filed or applied.
- harness-engineering/5 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept. The agent-boundaries/1 and /7 and harness-engineering/2 pointers to it still hold.
- Governing-idea flag for harness-engineering/5: the signed consolidate-tools-by-task and agent-writes-programs-over-tools and four unsigned ideas get drafts in review/harness-engineering-5-idea-rewordings-2026-11-26.md, not filed or applied; the signed tool-exposure-timing is compatible and stays unchanged.
- harness-engineering/6 replaced per its answer (principle, Default, Why, Changes when, check); audit open; question title kept. The map/3 pointer to it still holds.
- Governing-idea flag for harness-engineering/6: the signed match-compute-to-difficulty and six unsigned ideas get drafts in review/harness-engineering-6-idea-rewordings-2026-11-26.md, not filed or applied; the signed agent-predicts-own-remaining-cost and six unsigned ideas are compatible and stay unchanged.
- harness-engineering/7 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept; the pending harness-engineering/8, /11 and verification/2 prescriptions are not imported.
- Governing-idea flag for harness-engineering/7: the signed single-writer-agents and the unsigned fan-out-only-for-separable-work and same-model-swarms-fail-together get drafts in review/harness-engineering-7-idea-rewordings-2026-11-26.md, not filed or applied.
- harness-engineering/8 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- harness-engineering/7: Open note added that harness-engineering/8 is now owner-approved and also makes separate working copies optional; its body and audit unchanged.
- Governing-idea flag for harness-engineering/8: the signed parallel-tasks-collide-in-shared-files and six unsigned ideas get drafts in review/harness-engineering-8-idea-rewordings-2026-11-26.md, not filed or applied; concurrent-agents-conflict-through-reads is compatible, and hacks-spread-between-agents keeps its direct read record unchanged.
- harness-engineering/9 replaced per its answer (principle, Default, Why, Changes when, check), keeping the owner's redirect answer c; audit open; question title kept; the pending harness-engineering/10 is not imported. The review-surface/4 pointer to it still holds; harness-engineering/9 no longer depends on the pending review-surface/4.
- Governing-idea flag for harness-engineering/9: four unsigned ideas get drafts in review/harness-engineering-9-idea-rewordings-2026-11-26.md, not filed or applied; steer-stalls-with-questions is compatible and stays unchanged.
- harness-engineering/10 replaced per its answer (principle, Default, Why, Changes when, check), keeping the owner's no-silent-failure rule; its 2026-11-24 audit pass reopened for the new text; question title kept; the pending verification/2 and /4 are not imported. The agent-boundaries/6 and harness-engineering/9 pointers to it still hold.
- Governing-idea flag for harness-engineering/10: the signed bound-helper-process-footprint and the unsigned third-party-marker-shows-start-only get drafts in review/harness-engineering-10-idea-rewordings-2026-11-26.md, not filed or applied; the signed check-agent-config-in-code and check-a-setting-by-its-effect and five unsigned ideas are compatible and stay unchanged.
- harness-engineering/11 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; its context-engineering/7 and harness-engineering/4 Open notes resolved and removed; question title kept; the pending verification/2 is not imported. The signed context-engineering/7 is not edited.
- harness-engineering/7 and /10: Open notes updated that harness-engineering/11 is now owner-approved in chat; their bodies, checks and audits unchanged.
- Governing-idea flag for harness-engineering/11: the signed share-full-traces-between-agents and the unsigned agent-as-tool-or-handoff-by-turn-owner get drafts in review/harness-engineering-11-idea-rewordings-2026-11-26.md, not filed or applied.
