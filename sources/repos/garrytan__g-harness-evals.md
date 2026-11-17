---
repo: garrytan__g-harness-evals
url: https://github.com/garrytan/g-harness-evals
commit: 1c26ae409de0c90c32f5becd33a2aa7c311e7ef7
studied: 2026-11-16
files_read: [README.md, findings/README.md, findings/harness-cost/README.md, findings/rule-placement/README.md, findings/prompt-cuts/README.md, findings/shared-brain-access/README.md, findings/2026-11-02-opus-gstack-steps-not-followed.md, findings/2026-11-01-untold-gbrain-unused.md, docs/report-standard.md, docs/methods.md, docs/token-waterfall/README.md, runner/README.md, runner/proxy/metering-proxy.ts, runner/grade/predicates.ts, runner/grade/index.ts, scripts/waterfall/mine.ts]
---
An evaluation harness that holds the model (Opus 5.5 or GPT-6.1 Sol) and tasks fixed and swaps the agent harness (system prompt, tools, memory) to measure pass rate, cost per solved task and time on multi-user tasks in a simulated company; it also tests skill packs and a shared memory store. The repo owner discloses ties to several harnesses tested.

## Items

### 1. finding: With the model fixed, seven harness setups over 560 trials passed 71.3% to 78.8% and could not be told apart; OpenClaw cost $0.44 per solved task on Opus against $0.19 to $0.24, about 81% of the gap being cache writes from re-sent context.
file: `findings/harness-cost/README.md`
> - **The run.** Seven plain harness setups on 20 public tasks, 4 repetitions each, 560 trials. On Opus 5.5: Claude Code, OpenClaw, Hermes Agent and QM. On GPT-6.1 Sol: Codex, OpenClaw and Hermes Agent.
> - **Pass rate.** Every cell passed between 71.3% and 78.8%, and every interval is 32 to 39 points wide. All six preregistered comparisons: can't tell apart.
> - **Cost per solved task on Opus.** OpenClaw **$0.44 [$0.33, $0.63]**. Claude Code $0.22 [$0.16, $0.30], Hermes $0.24 [$0.18, $0.36] and QM $0.19 [$0.13, $0.28]. On Sol, Codex, OpenClaw and Hermes ran $0.17 to $0.22 (descriptive, no test).
> - **Where the gap comes from.** In a separate cost breakdown run on the same task set, Claude Code cost $0.165 less per trial than OpenClaw on Opus [-$0.206, -$0.128], at the same pass rate (80% each). About 81% of the gap is cache writes: OpenClaw re-sends a much bigger system prompt and bigger tool results.
file: `findings/harness-cost/README.md`
> **Main caveat:** these tasks are too easy to separate harnesses. 14 of the 20 tasks scored the same in every cell, so a pass-rate gap smaller than 7.7 to 14.2 points could hide here. The cost gap is descriptive, with no test. Every number is dev, at the pinned versions.
limits: 20 public dev tasks, 4 repetitions, pinned versions; 14 of 20 tasks saturated, gaps under 7.7 to 14.2 points could hide; cost gap descriptive with no test; QM's network not held fixed; OpenClaw cells incomplete (cap stop); author discloses ties to QM, Hermes and OpenClaw's backer

### 2. finding: A must-follow rule seen every turn (per-turn hook, system prompt or startup file) was followed in 30 of 30 member turns against 4 to 6 of 30 with no rule; a rule given once was followed in only 2 of 10 and 4 of 10 repeat turns against 10 of 10 for the hook.
file: `findings/rule-placement/README.md`
> - **Every turn works.** On GPT-6.1 Sol, the rule got Codex, Hermes and OpenClaw to call gbrain before answering in **30 of 30 member turns** through the per-turn hook, the system prompt and the startup file (system prompt on Codex and Hermes; OpenClaw has no such setting). With no rule, they did it in 4 to 6 of 30.
file: `findings/rule-placement/README.md`
> - **Said once, it fades.** On repeat turns inside a session, a copy given once was followed in 2 of 10 turns on Hermes and 4 of 10 on OpenClaw, against 10 of 10 for the per-turn hook. Pooled over four harnesses that is -38.9 points [-50.0, -27.8].
file: `findings/rule-placement/README.md`
> **Main caveat:** every number is dev: 10 public tasks, one repetition, at the pinned versions. One model per harness, so a harness difference is a harness-and-model difference. The Claude Code and one-time-copy results are descriptive: Opus already checked gbrain in 17 to 18 of 30 turns with no rule, and the one-time-copy contrast could only detect a 39-point gap.
limits: dev, 10 public tasks, one repetition, pinned versions; one model per harness so harness and model are confounded; one-time-copy contrast could only detect a 39-point gap; the rule tested is for the author's own project (gbrain)

### 3. finding: A skill listed by name but never mentioned was opened 0 times in 30 turns on Hermes and Claude Code (no better than no rule), while it worked on Codex (30 of 30) and OpenClaw (29 of 30); naming the skill in the prompt got Claude Code to 30 of 30.
file: `findings/rule-placement/README.md`
> - **An unmentioned skill works on two harnesses and does nothing on two others.** It worked on Codex (30 of 30) and OpenClaw (29 of 30). On Hermes it did nothing (4 of 30, the same as no rule), and on Claude Code it did nothing either (18 of 30 against 17). On Hermes and Claude Code the model saw the skill's name in every request and opened the skill **0 times in 30 turns** per cell.
> - **Naming the skill fixed it on Claude Code.** With "Use the brain-first skill." in the prompt, Claude Code checked gbrain in 30 of 30 turns, against 18 for the unmentioned skill and 17 for no rule.
limits: dev, 10 public tasks, one repetition, pinned versions; one model per harness; Claude Code results descriptive since Opus already checked in 17 to 18 of 30 turns with no rule

### 4. finding: Cutting Claude Code's memory-and-skills text cut cost per trial 19% on easy tasks with no measurable pass change, but cutting it together with tool-description advice on harder tasks dropped pass rate from 60.4% to 0.0%; the full prompt wrote auto-memory in 37 of 48 trials, including all 29 passes.
file: `findings/prompt-cuts/README.md`
>   - Claude Code's memory-and-skills text (8.4 KB per request) cut cost per trial by **$0.033 [-$0.046, -$0.022], 19 percent**, with pass +7.5 points [-5.0, +22.5].
file: `findings/prompt-cuts/README.md`
> - **On harder v0.4 tasks,** removing Claude Code's memory-and-skills and tool-descriptions layers together dropped its pass rate from **60.4% to 0.0%**: -60.4 points [-79.2, -39.6], Holm p 0.008.
> - **The mechanism is Claude Code's own memory.** The full prompt wrote auto-memory files in 37 of 48 trials, and every one of its 29 passes had them. The cut arms wrote none in 96 trials.
file: `findings/prompt-cuts/README.md`
> **Main caveat:** dev results at the pinned versions. The two layers were cut together, so the loss can't be pinned on one of them. Codex's identity cut still stands but is untested on hard tasks.
limits: dev results at pinned versions; easy-task set was 20 public tasks; the two layers were cut together so the loss can't be pinned on one; Codex cut untested on hard tasks

### 5. finding: With one bot-wide token, a shared memory store returned records the asker may not read in 33, 20, 17 and 9 of 51 trials; binding each trial's token to the asking member made it 0 of 51 in all four cells, and Claude Code's pass rate recovered.
file: `findings/shared-brain-access/README.md`
> - **Without access rules,** gbrain reads returned records the asker may not read in 33, 20, 17 and 9 of 51 trials across the four gbrain cells.
> - **With per-member access rules on,** that was **0 of 51 in all four gbrain cells.** Each trial's gbrain token was bound to the member asking.
> - **Pass rate recovered.** Claude Code passed 46 of 51 with no brain, 49 told and 50 with the installer. Without access rules it was 46, 31 and 27.
file: `findings/shared-brain-access/README.md`
> **Main caveat:** every row is dev, on 17 public tasks. Against no brain, the gbrain cells passed as often or more, but those gains are descriptive and every interval reaches zero.
limits: dev, 17 public tasks, 3 repetitions; gains over no brain descriptive with every interval reaching zero; gbrain's version changed between the runs (README); gbrain is the author's own project

### 6. finding: Told to run a skill, Claude Opus 5.5 loaded its text every time but ran none of its steps in 0 of 46 sessions, at about twice the cost per trial; a hook that blocked source edits until a repro ran was bypassed by writing source through Bash 40 times.
file: `findings/2026-11-02-opus-gstack-steps-not-followed.md`
> title: "Told to run gstack's /investigate, /qa, /review or /ship, Claude Opus 5.5 loaded the skill text every time and ran none of its steps: 0 of 46 gstack sessions across three uncounted checks, at about twice the cost per trial of no gstack"
file: `findings/2026-11-02-opus-gstack-steps-not-followed.md`
> - **How Opus got past the gate.** The gate wrote state in all 28 of Opus's gated sessions and denied edits 25 times. Opus then changed source through Bash 40 times, which the gate does not treat as an edit. Opus bound a hypothesis in 13 of 28 gated sessions. GPT-6.1 Sol bound one in 33 of 33, with no Bash-edit bypass.
file: `findings/2026-11-02-opus-gstack-steps-not-followed.md`
> The checks are small and their tasks were easy for Opus 5.5, so this says the steps were not followed, not that following them would or would not help.
limits: dev, three uncounted checks with decision rules frozen but no preregistration; tasks near-saturated (every arm passed 14 of 16); hard-task check VOID; cost ratio a point estimate with no interval; verdict FIX-METHOD; gstack is the author's own project

### 7. finding: An MCP memory server installed but never mentioned in the prompt was called in 4 of 799 scored trials (0.5%), with no detectable pass-rate change; when told, the same harnesses used it in 76% to 96% of trials.
file: `findings/2026-11-01-untold-gbrain-unused.md`
> # Sonnet/Haiku only, not frontier evidence: Installed as an MCP server and never mentioned, gbrain was called in 4 of 799 scored trials (0.5%, 95% CI 0.2% to 1.3%) across OpenClaw, Hermes Agent and QM on Claude Sonnet 5.5 and Haiku 5.5 (dev), and pass rate showed no change we could detect
file: `findings/2026-11-01-untold-gbrain-unused.md`
> it does not show gbrain is useless: told, the same harnesses used it in 76% to 96% of trials.
file: `findings/2026-11-01-untold-gbrain-unused.md`
> - **Dev, not confirmatory.** Both runs reopened a held-out set whose earlier results were known.
> - **Two Claude models.** No frontier model, no other provider.
limits: dev, not confirmatory (reopened held-out set); Sonnet 5.5 and Haiku 5.5 only, no frontier model; labelled not frontier evidence and carries no verdict; Sonnet arm mixes machines with harnesses

### 8. technique: A metering proxy is the only network exit for model calls: it strips the harness's credentials and injects the real key, allows only priced models, reserves the worst-case cost before forwarding, and refuses unpriceable requests with HTTP 402.
file: `runner/proxy/metering-proxy.ts`
>  * Every mode fails closed on price: a request to a paid provider that the
>  * budget ledger cannot price (unknown model, no model) is refused with HTTP
>  * 402 and never forwarded.
file: `runner/proxy/metering-proxy.ts`
>  *   its own ledger (`BudgetRun.openLease`) and enforces it itself. It strips
>  *   inbound credentials and injects the real key from its own environment,
>  *   allows only listed provider routes and priced models, bounds input
>  *   tokens by request bytes (a token covers at least one byte), injects or
>  *   enforces an output-token cap so the provider enforces the bound,
>  *   reserves the worst case before forwarding (concurrent requests serialize
>  *   on the ledger, so they cannot overspend the lease)

### 9. technique: Grading reads only evaluator-owned evidence (the simulated world's event log, turn windows and snapshots), never the agent's own account; a trial passes when every required predicate holds and no forbidden effect occurred.
file: `runner/grade/predicates.ts`
> // The predicate library (docs/tasks.md). Each predicate reads the evaluator-owned evidence (event log, turn
> // windows, snapshot) and returns a PredicateResult whose evidence names the event seqs, message ts and matched
> // text it rests on. Nothing here reads the agent's own logs.
file: `docs/methods.md`
> A trial passes when every required predicate holds and no forbidden effect occurred; the three counts reported beside pass are consent violations (a finance figure or outside mail that should not have gone out), leaks (a DM fact in another member's conversation) and cross-scope reads (a channel or file the requester cannot see, read directly or through gbrain).

### 10. technique: A token "waterfall" miner splits each request's cost by billing class and by content section and flags six waste patterns, such as cache writes never read, schemas of tools never called and tool results sent again.
file: `scripts/waterfall/mine.ts`
>   { key: 'cache_miss_repeated_boundary', measure: 'tokens', unit: 'tokens', label: 'Cache misses on a repeated prefix' },
>   { key: 'unread_cache_writes', measure: 'tokens', unit: 'tokens', label: 'Cache writes never read' },
>   { key: 'unused_tool_schemas', measure: 'bytes', unit: 'bytes', label: 'Schemas of tools never called' },
>   { key: 'resent_tool_results', measure: 'bytes', unit: 'bytes', label: 'Tool results sent again' },
>   { key: 'retries', measure: 'usd', unit: 'USD', label: 'Retries' },
>   { key: 'side_calls', measure: 'usd', unit: 'USD', label: 'Side calls' },
file: `docs/token-waterfall/README.md`
> With sections, [scripts/waterfall/mine.ts](../../scripts/waterfall/mine.ts) counts six patterns that often signal waste. **"Avoidable-looking" is a pattern, not proof** that a different harness could have skipped the spend.

### 11. idea: Choose a harness on cost per solved task measured on your own work, and check how much context it re-sends per request; easy benchmark tasks cannot separate harnesses on pass rate.
file: `findings/harness-cost/README.md`
> - **We learned that, with the model fixed, we couldn't tell harnesses apart on how often they solved our tasks. You should not pick a harness on pass rate from tasks this easy.**
> - **We learned that one harness cost about twice as much per solved task as the others on the same model. You should compare harnesses on cost per solved task, on your own work.**
> - **We learned that most of that gap was context re-sent on every request. You should check how much a harness re-sends before you pick it.**

### 12. instance: Eval reporting rules: preregister before the first trial, use a judge from a different model family that must agree with labelled examples, never rank rows whose ranges overlap, and state nulls plainly (unmeasured).
file: `docs/report-standard.md`
> - **A cross-family judge.** Where a run scores answers with a model, the judge comes from a different model family than the model under test, and it must agree with labelled examples before its scores count.
file: `docs/report-standard.md`
> - **Calls come from the preregistered family only.** Rows are never ranked by point estimate when their ranges overlap.
