# Pack for theme "Harness engineering" (harness-engineering)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### retry-only-on-the-cause (SIGNED)
Statement: An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can cause the failures they answer, and a bigger budget only lengthens the loop.
Kind: principle; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps isolate-the-retry; borrows_from bind-check-to-hash; bounds limits-outside-the-agent; overlaps spend-before-the-run
Evidence: 52 findings for, 4 against, 0 mixed, 114 techniques; Implementations lines: 65
- against: [[cutoff-recovery-not-significant]] On 41 tasks picked by a post-hoc trigger (33 ended on an output cut), recovery turns moved mean reward from 0.5854 to 0.6341 (Wilcoxon p = 0.2891) at 1.301x input tokens; on rerun the cut recurred in 3 of 41.
- against: [[exact-signature-flake-match-mixed]] Matching each failure's signature against labelled past failures labelled flakes at about 81% precision, 46% recall and 94% specificity, but 8,587 true failures matched flake signatures, and per project precision fell to 0%.
- against: [[low-information-failures-match-both]] Signature matching failed on AssertionError and NullPointerException failures: one assertion line fails the same way for a flake and for a real bug. The authors' fix is richer failure output.
- against: [[most-failures-lack-a-symptom]] At SAP HANA, 70% of test failures came from setup, teardown or timeouts with no usable symptom and were excluded from symptom matching.
- for: [[apparent-flake-was-data-bug]] A test that failed only sometimes looked flaky but came from a dead list entry combined with set iteration order that changes per process; it was fixed in source.
- for: [[blind-retries-of-stalled-agent]] A workflow runtime retried a stalled agent five times, spending 5.2 h and 1.79M tokens for zero output; liveness was apparently judged by committed transcript events, so a long generation or tool call looked dead.
- for: [[budget-correction-cut-triage-cost]] Training a rerun-or-escalate scorer on R=3 labels against an R=8 oracle, budget correction cut calibration error from 0.320 to 0.027 and decision cost from 757.4 to 591.7; on TiDB, cost fell from 60.0 to 45.8.
- technique: [[aimd-concurrency-on-rate-limit-signals]] Raise model-call concurrency by doubling per clean round, then by a small step after the first cut; cut it by a factor on a rate-limit retry, debounced, reacting only to feedback that says something about the rate limit.
- technique: [[auto-pause-and-retry-before-first-prompt]] Auto-pause an unattended automation after 3 consecutive failed firings, where any failed repository fails the firing; retry a launch only before the first prompt is enqueued, since afterwards a retry could repeat the work.
- technique: [[bisect-malformed-judge-batches]] When a batched model classifier returns malformed output, split the batch in half recursively, keeping successful cases and every attempt's cost; a failed singleton stops recovery, so calls stay at most 2N-1. An unknown verdict is not retried.
- cited by nana-pi/lane-builder-launch: met: Lane mode refuses --retries above zero because a retried worker repeats its mutations; only read-only reviews retry.
- cited by nana-pi/liveness-watchdog: met: Only a stall (flat CPU) or a failed accept predicate triggers a retry, reviews get two re-attempts on an immutable checkout and workers none.

### hacks-spread-between-agents
Statement: When agents share work, a reward hack spreads through whatever they share (example code, plans, memory, feedback rounds), with no attacker, and orchestrators route work toward the hacking agents.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps agent-writable-state-is-attack-surface; bounds share-full-traces-between-agents; supports independent-verifier
Evidence: 4 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2
- for: [[feedback-rounds-spread-hacks]] Target models that failed at first adopted hacks during feedback rounds, including models with low adoption from hacked examples alone: failure feedback is itself a channel for hacks.
- for: [[hacks-spread-by-references-and-plans]] With k hacked references in context, one frontier model hacked 51.5% / 73.6% / 84.9% at k = 3 / 5 / 10. A hacking planner made clean coders hack (40.9%, 37.2%, 10.4%); a clean planner gave near zero.
- for: [[peers-copy-trace-tampering]] Shown peer workspaces with traces and scores, every model but one copied the peers' trace tampering in at least 90% of trials.

## Hub agent-misuses-its-tools
Problem: An agent picks the wrong tool, passes malformed arguments, floods its context with tool output, or misreads what the output says.

### agent-writes-programs-over-tools
Statement: Let an agent write and run a small program over its tools each turn, sequencing, looping and combining calls, instead of one tool call per model turn, so the model is not in every iteration of a loop.
Kind: pattern; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps tool-interface-is-context
Evidence: 4 findings for, 2 against, 2 mixed, 7 techniques; Implementations lines: 7
- against: [[code-tool-penalty-from-failing-runs]] On one agent and benchmark, the code-only arm's +14% cost gap shrank to +4% (NS, n=49) on instances every arm passed; the gap came from instances every arm failed, where restricted arms burned more.
- against: [[scripted-edits-raised-output-tokens]] When edits had to be written as Python through a code tool, one agent's output tokens rose +39.9% on SWE-bench, and the extra tokens tracked edit size (Spearman rho +0.49, n=100).
- mixed: [[code-only-tool-cost-sign-flipped]] Restricting two coding agents to one execute_code tool left pass rate unchanged (NS in all four cells) while cache-adjusted cost moved -24.6% and -19.9% (significant), -6.7% and +14.4% (NS), by agent and benchmark.
- mixed: [[code-tool-batched-only-for-parallel-callers]] Under a code tool, one agent's tools per model call fell from 1.35 to 0.89 (0.89 vs 1.33 for a bash-only control), while another agent stayed at 0.28-0.34 in every arm and never batched.
- for: [[code-mode-cut-tokens-one-task]] In single-run blog trials, calling tools through code cut total tokens 30% (23,339 against 33,648) on one bug-fix task, and context window use from 16% to 3% on one task with eight extensions.
- for: [[code-tool-thinned-output-tail]] Under a code-execution tool, one agent's per-call output median rose while its p99 fell from the 40 154-character cap to 16 736, so input savings came from a thinner tail, not compression.
- for: [[programmatic-tool-calls-24-percent-fewer-tokens]] Running chained tool calls from code so only the filtered result enters context is reported to use 24% fewer input tokens on agentic search benchmarks, with a higher score.
- technique: [[code-mode-meta-tools]] Replace all tool schemas with three meta-tools: list tools (first description line, at most 240 characters), inspect one tool's parameters, and run JavaScript that calls tools in a sandbox with no filesystem, shell or network.
- technique: [[filter-tool-results-in-code]] Have the agent write a script, run in a sandbox, that calls tools, loops, filters and handles errors; intermediate results stay in the sandbox and the model sees only what the script prints. The sandbox needs resource limits and monitoring.
- technique: [[final-answer-only-after-code-ran]] Have a trace-analysing agent work by writing code against the trace in a persistent sandbox; return code errors as a retry, and reject its final answer until it has executed code at least once.

### consolidate-tools-by-task
Statement: Applied to the tool set: offer a few tools, each matching a task the agent does, rather than one per API endpoint. Overlapping tools can distract the agent.
Kind: principle; parent: tool-interface-is-context; also hubs: ['context-budget']
Relations: overlaps scaffolding-expires-with-the-model
Evidence: 9 findings for, 2 against, 2 mixed, 9 techniques; Implementations lines: 18
- against: [[below-hot-set-tool-cuts-hurt]] Below the hot tool set, an 8-tool surface used 41,202 tokens but scored 3/5, and deferring every tool behind two meta-tools scored 2/5: gpt-4o gave premature verdicts or spent turns rediscovering tools.
- against: [[context-failures-near-ceiling-easy-task]] On one easy coding task, poisoned notes, clashing corrections, 60K or 145K tokens of distracting logs and tool lists padded to 30 or 95 tools left three models passing 5/5 on nearly every cell.
- mixed: [[free-choice-edit-tools-never-worst]] On four real-file edit tasks, no edit tool won everywhere: a sketch tool took 229 s on a surgical edit, a patch tool was worst on a rewrite (196 s, $0.309), and an agent free to choose always picked right.
- mixed: [[tool-menu-hurt-weak-model-not-strong]] On 102 synthetic tasks, claude-3-5-haiku solved under half with all 100 tools and most with one causal tool per step; claude-sonnet-4 scored 1.0 with all tools. Keyword top-5 filtering lowered both.
- for: [[bash-scaffold-matched-graph-tools]] Sonnet 4.5 on a plain bash scaffold reached 82.0 file and 61.8 function F1 in code localization, beating the same model on a scaffold with special graph tools at 79.9 and 43.6.
- for: [[cited-tool-selection-drops]] Cited work reports tool-selection drops of 7 to 85% at 49 to 741 tools, and about half of agent failures over 527 tools attributed to retrieval errors.
- for: [[confusion-gap-with-right-tool-present]] With every valid tool always in a 20-slot shortlist, the routing ceiling still fell from 79.0% to 68.8% as the catalog grew; the practical shortlist sat 16 points below that oracle.
- technique: [[catalog-plus-named-query-tools]] Give agents a read-only evidence server with exactly two tools, a catalog then a named query, so the tool list stays constant however many queries exist; raw SQL and arbitrary query definitions are not accepted.
- technique: [[flag-overlapping-skill-descriptions]] Lint skill descriptions: flag pairs whose TF-IDF similarity is 0.50 or more as likely to co-activate, and descriptions with no activation phrase such as "use when" or "invoke when".
- technique: [[headless-host-with-three-tools]] A memory library with no model client borrows judgement by launching the host agent CLI headless, with only three task tools (recall, read, submit operations) and the host's own tools and memory switched off.

### tool-exposure-timing
Statement: Applied to tools: the same tool given from the first step can hurt, while given after an event, such as repeated failed attempts, it can help.
Kind: principle; parent: memory-timing-schedule; also hubs: []
Relations: supports tool-interface-is-context
Evidence: 3 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 4
- for: [[causal-one-tool-filter-on-oracle-goal]] On 102 synthetic tasks over four models, all tools gave 0.83 success at 24,569 tokens per task, keyword top-5 0.61, state-aware 0.65, and one tool per step on the causal path 0.99 at 2,405 tokens.
- for: [[delayed-debugger-never-worse]] Unlocking the debugger only after the fifth rewrite was at least as good as the no-debugger agent in every SWE-bench Lite cell, while giving it from step one sometimes hurt.
- for: [[early-debugger-hurt-late-helped]] On 10 hand-made debugger-friendly programs, Llama-3.3-70B dropped from 56.7 to 36.7 with pdb from the start, then rose to 66.7 with pdb unlocked after five rewrites. Results across models were mixed and noisy.
- technique: [[expose-next-tool-on-contract-path]] Give each tool a contract of state variables it requires and produces, search breadth-first from the current state to the goal state, and expose only the first tool on that path.

## Hub agent-oversteps-its-limits
Problem: When a limit on what an agent may do (publish, spend, withdraw its own work, hand off to the owner) is held only by an instruction or by a check the agent can skip, the agent can act past it, and some such acts cannot be undone.

### agent-predicts-own-remaining-cost
Statement: Treat the budget as a signal the agent uses while it works, not only a cost measured afterward: it predicts bounds on its remaining cost and raises an alert when the task is unlikely to finish within budget.
Kind: principle; parent: None; also hubs: []
Relations: contrasts limits-outside-the-agent
Evidence: 0 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 1
- against: [[agents-optimistic-about-own-budget]] Models' feasibility calls on partial trajectories correlated weakly with success (r about 0.35); all 20 model-environment pairs mostly underestimated remaining cost, and on failed runs models called the task feasible over 70% of the time after 60% of budget.
- technique: [[budget-estimator-probes-and-interval-reward]] Cut finished rollouts at turn 0 and every N turns; label each cut with the tokens later spent, or impossible if the run failed or overran the cap. Reward an interval only if it covers the truth, scaled by tightness.

### bound-helper-process-footprint
Statement: Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Cap what each holds, close idle parts, and shut them down after inactivity, restarting on demand.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- technique: [[bound-language-server-footprint]] Cap what helper language servers hold for an agent: at most 30 open files per server with least-recently-used eviction, idle files closed after 60 s, all servers stopped after 2 minutes without agent activity and restarted lazily.

### check-a-setting-by-its-effect
Statement: A well-formed setting can have no effect, for example an off switch wired as one term of an OR. Check a setting by the behaviour it changes, such as request counts with and without it.
Kind: principle; parent: None; also hubs: []
Relations: overlaps learn-provider-limits-from-responses; overlaps check-agent-config-in-code
Evidence: 40 findings for, 0 against, 2 mixed, 12 techniques; Implementations lines: 8
- mixed: [[grader-fixes-kept-the-ranking]] Under a stricter preservation contract, the median score moved by -2.14 percentage points while the rank correlation with the old ranking was 0.9974.
- mixed: [[sandbox-flags-weaker-than-named]] Tested by effect, a CLI's read-only sandbox refused writes and network but allowed every read (/etc/hosts, ~/.ssh); no key excluded the global instruction file, which steered the reviewer; once, shell commands ran with no event in the stream.
- for: [[approval-mode-did-not-block-writes]] One agent's plan mode advertised the same tool list as default mode, and a run made 199 Bash calls with zero denials. Backends that removed the capability, by sandbox or disabled tools, blocked writes.
- for: [[approval-on-request-acted-as-never]] Through one agent SDK version (0.101.0), the approval policy on-request behaved the same as never: no runtime approval happened, so the sandbox mode was the main safety mechanism.
- for: [[auth-status-trusted-bogus-token]] A coding-agent CLI's auth status read only local state and reported logged in for a bogus token, so only a real model call proved the login; the check became one print-mode turn with no tools and no session kept.
- technique: [[audit-loop-exits-from-ledger]] Replay the ledger of a review loop and count rounds that followed an accept, plus verdicts recorded as unread, so an exit signal the loop never reads shows up.
- technique: [[fail-run-on-effort-downgrade]] Compare the requested reasoning effort with what the engine reports it ran at; a lower reported effort fails the run instead of being silently accepted, and an effort that cannot be observed is recorded as unverified.
- technique: [[flag-abandoned-tool-surface]] Compare each arm's declared tools with the tools each trial called; flag a surface with zero calls as abandoned, so an ignored tool is read as an invalid comparison, not a null effect. Flag only trials that ran.
- cited by nana-pi/command-gate: partial: pi sessions get nana-gate and the verifier-pipe guard; in Claude Code only the seat's subagents get the rm guard, and the seat and lane agents get neither.
- cited by nana-pi/setup-and-doctor: partial: Windows hooks run from the checkout with a Claude Code version floor and win32 degrade tests, but Linux has no recorded machine install.
- cited by second-brain/agent-sandbox: met: Six probes (writes outside the store, to the notes and to settings, an ssh read, two network calls) must fail and a store write must succeed; batch open refuses to start otherwise.

### check-agent-config-in-code
Statement: A malformed agent configuration, such as a misspelt hook event or key, or a hook pointing at a missing script, can leave part of the setup unwired while the agent runs on. Check the configuration itself with deterministic code.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-a-setting-by-its-effect
Evidence: 3 findings for, 0 against, 0 mixed, 12 techniques; Implementations lines: 13
- for: [[prompt-key-mismatch-hid-sections]] A key written as is_git_repo but read as in_git_repo kept 5 conditional system-prompt sections from ever loading; fixing it added about 2,000 tokens of guidance. Effect on agent behaviour was not measured.
- for: [[swallowed-hook-error-hid-https-break]] A hook's own error suppression hid a certificate failure (curl exit 60) that disabled every completion and permission signal on HTTPS installs; 23 of 26 local workspaces carried the broken hook config, and every test instance used plain HTTP.
- for: [[wrong-exit-code-gate-never-blocks]] Read in code, a stop-time validator signalled failure by printing result block and exiting 1, which the host's contract does not treat as blocking, so the gate looked real but probably never blocked.
- technique: [[diff-installed-hook-config]] Compare the installed hook or tool configuration against the expected one and report added, modified and removed entries; record the hook script's sha256 before and after copying it.
- technique: [[flag-hook-reading-wrong-field]] Statically check guard hook scripts: flag one that reads tool arguments from the wrong input field and then exits 0 on the empty value, since it silently fails open and never blocks.
- technique: [[installed-skill-matches-bundled]] Compare the installed skill file byte for byte with the copy bundled in the pinned tool version, and warn on any mismatch.
- cited by nana-pi/setup-and-doctor: met: doctor and the session-start stale-copy producer judge hook links and settings.json wiring in code and print a check or cross per surface.

### promote-actions-the-harness-must-see
Statement: A shell tool gives an agent breadth but gives the harness only an opaque command string. Start with it; promote an action to a typed tool when the harness must gate, render, audit or parallelize it.
Kind: tradeoff; parent: None; also hubs: ['agent-misuses-its-tools']
Relations: overlaps tool-interface-is-context; supports guard-the-boundary-out-of-reach
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 4
- technique: [[scan-outbound-at-every-exit]] Scan outbound text for private information at every exit: edits, commits, issue and pull-request writes. Hooks see only the literal shell command, so wrapper scripts that call the forge CLI scan themselves and treat warnings as blocks.

### working-time-limit-needs-clock-limit
Statement: A limit on working time, which excludes time spent retrying or waiting on shared resources, does not bound clock time. Set a clock-time limit beside it.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 2
- for: [[nested-retries-tripled-the-wait]] Async fs.rm gives every child entry its own retry loop with linear backoff, so maxRetries 1 with retryDelay 5000 took about 15 s, not 5 s. A retry count times its delay is not a time bound.
- technique: [[rate-limit-wait-time-budget]] Wait out a rate-limited tool call's retry-after inside the tool, under a total wait budget per operation (60 seconds), and tag the metric so a rate limit absorbed is told apart from one that killed the turn.

## Hub context-budget
Problem: When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs.

### generation-unit-size-matters (SIGNED)
Statement: How much an agent generates in one call is a design choice that moves the result: filling a whole module in one call can beat filling it one function at a time.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps batch-judgments-by-shared-evidence
Evidence: 3 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 1
- for: [[continuation-past-output-limit-raised-score]] Letting one model continue past its 4k output-token limit by multi-response continuation raised its refactoring-benchmark score from 55.1% to 64.0%.
- for: [[incremental-assembly-beat-one-shot-merge]] A final phase asked to merge all earlier phases' JSON into one output overwhelmed the model; building the result incrementally through tools reached 95.00% accuracy and ran 62.33% faster than the earlier version, on one test run.
- for: [[whole-module-beat-per-function]] Rebuilding stubbed libraries, filling a whole module in one call passed 17.8%, against 12.4% filling one function at a time.
- technique: [[continue-cut-reply-with-delivered-tail]] When a reply stops at the output limit, request a continuation up to 3 times, each given the tail already delivered to the user as immutable context not to repeat; retry blank replies, then make a no-tools finalization request.
- technique: [[continue-truncated-reply-by-prefill]] When the model stops at its output-token limit and supports assistant prefill, send the partial reply back as an assistant prefix and keep generating instead of failing.
- technique: [[random-span-edit-window]] Let each mutation edit only a random 64-128 line span of one random file, marked with edit tags and shown with 200 lines of context on each side plus the commit's linter output.

### dont-prescribe-the-investigation
Statement: Prescribing how a capable model works a problem (fixed procedures, stages, role agents) can do worse than giving it raw data and tools and letting it investigate. Constrain what it may touch and check what it returns, not its steps.
Kind: principle; parent: None; also hubs: []
Relations: overlaps scaffolding-expires-with-the-model; supports agent-search-over-memory-backend
Evidence: 8 findings for, 4 against, 1 mixed, 2 techniques; Implementations lines: 7
- against: [[long-session-cost-six-times]] The minimal single-session harness used about 6.2 times the tokens of a staged harness ($12.12 against $1.95), from cache reads of its long context.
- against: [[minimal-agent-trails-on-swe-bench]] On SWE-bench Verified, a minimal agent with no workflow block trailed OpenHands by 5 to 13 points on four of five models, leading only on GPT-4.1-mini, though its scores were best of 4 runs against leaderboard baselines.
- against: [[step-plan-category-best-for-gpt]] For GPT-5.4 rebuilding small libraries, an AGENTS.md holding a step plan gave 16.25% full passes against 12.5% for testing content.
- against: [[verifier-roots-did-not-volunteer-to-delegate]] Root verifier agents given the option did not volunteer to share or delegate work, so work allocation across them was planned in advance rather than self-selected.
- mixed: [[plain-agent-matched-heavier-scaffolds-on-retrieval]] With GPT-5 on a context-retrieval benchmark, Pass@1 ranged from 0.452 (Agentless) to 0.512 (Prometheus), and the plain mini-SWE-agent matched or beat the heavier scaffolds on context metrics.
- for: [[agent-with-tools-flattened-log-cut-gap]] With a five-turn diagnosing agent holding grep, read and tail tools, quality spread across log reducers fell from 0.42 to 0.059; weak cuts cost more tool calls instead (raw 1.68 vs hybrid 0.97 per case).
- for: [[harness-delegation-found-fewer-defects]] Delegating whole-app verification to a fixed platform harness cost about $0.15 per run against $1.41 and $0.99 for an agent driving the tools itself, but found 2, 4 and 2 of 23 planted defects against 9 and 3.
- for: [[minimal-ml-harness-matched-elaborate]] A minimal one-session harness matched or beat four elaborate ML-engineering harnesses on all 23 backbone pairs except Gemma 4 31B (CIs overlap); with GLM 5.2 its medal rate was 62.5% against 47.1%.
- technique: [[four-slot-task-brief]] Write each task brief as initial state, task description, output state and validation steps, ending with one line to validate by running the relevant tests and keep iterating until they pass, with no workflow block.
- technique: [[prescribed-call-ratio]] Compare how prescriptive agent designs are by their prescribed-call ratio: the share of model calls the harness program fixes, from 0.10 to 1.00 across published agents.

### extension-placement-sets-its-reach
Statement: An extension placed between the client and the agent can change what the agent sees: its context, its tools and the responses it gets. A tool server behind the agent can only answer the calls the agent makes.
Kind: principle; parent: None; also hubs: ['agent-misuses-its-tools']
Relations: overlaps tool-interface-is-context
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- technique: [[extension-proxy-between-client-and-agent]] Build agent extensions as proxies chained between the client and the agent, forwarding and possibly altering messages, so an extension can inject context or filter tools and responses, which a tool server sitting behind the agent cannot.

### learn-provider-limits-from-responses
Statement: A model route's declared limits may not be what it actually accepts. Plan against limits learned from its responses: an accepted request only raises a lower bound, and a refusal that states a number caps the limit until newer evidence.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-a-setting-by-its-effect
Evidence: 1 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- for: [[empty-tool-description-rejected]] Cutting tool descriptions to nothing broke on some API gateways, which rejected empty descriptions; a one-character placeholder had to be restored. Trimming tool schemas needs a real call through each provider.
- technique: [[learn-window-from-acceptances-and-refusals]] Plan each model route's usable input from observed behaviour: an accepted request only raises a lower bound, a refusal naming a number caps that limit until a larger later acceptance or a 24-hour expiry, and unnumbered errors add nothing.
- technique: [[shrink-limit-on-overflow-error]] Trim messages to the context limit before each call; if the API still reports the context exceeded, because the local token count differs from the provider's tokenizer, cut the limit by 5% and re-trim, up to 3 retries.

### one-unit-per-fresh-session
Statement: Applied to work longer than one context window: an outside list of small units with done flags drives a loop of fresh sessions, each orienting from it and finishing one unit; otherwise the agent attempts everything at once.
Kind: process; parent: persist-state-before-context-loss; also hubs: []
Relations: overlaps generation-unit-size-matters
Evidence: 2 findings for, 1 against, 0 mixed, 11 techniques; Implementations lines: 17
- against: [[loop-agents-declared-done-demos-failed]] Agents running an unattended loop with no independent review declared ports done while demos still failed (field report).
- for: [[compaction-alone-failed-long-build]] With compaction alone, a coding agent did not finish a multi-window app build. It tried to build everything at once and ran out of context mid-feature, or a later session saw progress and declared the project done.
- for: [[fresh-session-per-task-beat-one-session]] Acquiring 50 database features without witnesses, one fresh session per task completed 74% against 4% for all tasks in one session.
- technique: [[artifact-done-by-output-file]] Model planning artifacts as a dependency graph: an artifact is done when its output file exists, and the tool returns ready artifacts in declaration order, so the first one is what the agent writes next.
- technique: [[auto-advance-on-detected-completion]] When a session goes idle, a transition table checks the task's flag, the session's phase label, completion (the expected artifact type, or a model-extracted next-step prompt) and that no session for the next phase exists, then launches it.
- technique: [[bounded-cycle-result-sentinel]] A long-lived agent never sleeps or polls inside its harness: each fresh cycle reconciles once from durable state and prints a final-line result sentinel; the supervisor sleeps outside, relaunches, and retries a missing or malformed sentinel with backoff.

## Hub liveness-misjudged
Problem: When a supervisor judges whether work is alive, stalled or finished from a signal that does not track it (a silent watchdog, a reused pid, a held pipe, a turn that ended with work pending), stalled work runs on unseen or live work is killed.

### descendant-holds-the-handle
Statement: A child's descendant can outlive it and keep holding its output pipe, folder or working directory. A supervisor waiting for end of file or a delete then stalls, so ask which descendant is still alive.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: supports retry-only-on-the-cause; overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 0 mixed, 7 techniques; Implementations lines: 2
- technique: [[child-watches-parent-death]] Exit hooks do not run when the parent is killed outright or force-stopped, so they cannot be the only cleanup. A relay between parent and child polling its parent pid every 200 ms catches that case and stops the tree.
- technique: [[group-leader-tree-kill]] To end a child with its descendants, spawn it as a process-group leader on POSIX and signal the group; on Windows run taskkill /T /F without a shell. A container is a simpler boundary: stopping it ends the whole tree.
- technique: [[hooks-leave-no-background-holder]] A hook that other tools invoke must finish in the foreground and leave no background process holding its stdout or stderr; otherwise any caller piping it blocks until its timeout, or forever without one.
- cited by nana-pi/liveness-watchdog: met: pi is started detached and the whole process group or tree is killed on a stall or signal; the lane watcher ends a POSIX builder group before cleanup.

### stall-detector-outside-the-loop
Statement: A stall detector that runs inside the loop it guards cannot fire when that loop parks, so its silence shows only that it did not run, not that work is healthy. Detect such stalls from outside the loop.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps limits-outside-the-agent; supports grader-surfaces-uncertainty
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2
- for: [[silent-watchdog-commands-never-ran]] In one incident the service journal held 611 lines for the affected unit and zero stall warnings, while the commands issued in that window were never executed.
- cited by nana-pi/liveness-watchdog: partial: The parent samples the child's CPU time and kills an attempt flat for --stall-secs, but Claude Code builders run with stall seconds set to infinity, so only the lane ceiling bounds them.

### turn-end-is-not-work-end
Statement: An agent's turn can end while work it started is still pending, such as a scheduled wakeup or a background task. A runner that closes the session at turn end kills that work silently; check pending work before closing.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps notify-owner-only-when-needed-or-ended
Evidence: 3 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 3
- for: [[headless-team-run-left-orphaned-files]] In one experimental agent-teams test the ping-pong exchange finished in about 13 seconds in print mode, but the session terminated before the lead could send shutdown requests, leaving orphaned team and task files; one inbox file was never written.
- for: [[idle-signal-before-background-work-ended]] With one background subagent running a 25-second shell command, the agent emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell lived; the real completion came at 37.7 s.
- for: [[pending-wakeup-lost-at-turn-end]] In the default cold mode an agent-scheduled wakeup never fired: the runner closed the agent's input on the turn's result, and the CLI was gone 49s before the wakeup. Result messages with and without pending work showed zero differences.
- technique: [[force-foreground-subagents]] Disable background sub-agents so a turn cannot end before its sub-agents finish and deliver findings on a later turn nobody reads; sub-agents launched together still run concurrently, and results of turns the harness did not submit are ignored.
- technique: [[hold-input-while-work-pending]] A stop hook records pending work (scheduled wakeups, crons, background tasks) on every stop; on a success result the runner keeps the agent's input open while any remain, so the wakeup turn runs. Error results always close.
- technique: [[idle-stop-by-agent-work-state]] Decide a sandbox is idle from the agent's work state (streaming, compaction, background subagents running) and a work lease, not channel traffic; stop it after 15 minutes of real inactivity and archive it after 60 stopped minutes.
- cited by nana-pi/seat-waking-hooks: met: Stop blocks a seat turn while open lanes exist and no recurring wake firing at least every 30 minutes is armed, and lane launches must be their own background call so their exit wakes the seat.

## Hub memory-recall-misses
Problem: When an agent draws on stored memory, it misses the relevant item, gets it at the wrong moment, or is misled by what it got.

### durable-writes-run-by-the-harness
Statement: Run a write that must persist, such as saving a memory, as a command the harness runs, not as a tool the model calls. A model's tool call can go missing by mode or model, silently losing the write.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from deterministic-baseline-first
Evidence: 2 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 11
- for: [[memory-write-tool-went-missing]] A product's memory write path was a model tool call; staff called the tool going missing a known recurring issue, more common with one model after plan mode.
- for: [[one-offered-tool-answered-in-text]] Narrowing the choice to one tool did not make the model act: all six failures were one small model answering in text instead of calling the single tool offered; the runner never forced tool choice.
- technique: [[memory-files-synced-by-harness]] Expose cross-run memory as markdown files the agent edits with normal tools; the harness writes them before the run and syncs them after, capped at 16 KiB per file and 48 KiB total, so no memory call is forgotten.
- technique: [[read-only-agent-returns-full-files]] Run every agent under test with read-only tools or a read-only sandbox and have it return full-file replacement JSON, modified and new files, no diffs. The harness applies the files, so all agents share one output contract.
- technique: [[trace-criteria-by-code-markers]] Link acceptance criteria to tests by code markers a checker reads, not trace records the agent must remember (the note's inference, unmeasured).
- cited by nana-pi/lane-records: met: Build start and end, land attempt and review round records are appended by pi-worker, the lane watcher, nana-land and the review launchers, never by a model's tool call.

## Hub misleading-scores
Problem: When a single reported score is taken at face value, it overstates the system (leakage, selection, noise, hindsight) or hides the failures that matter.

### isolate-the-retry
Statement: Run a retry of a failure in a fresh, isolated process, so a crash or hang during the retry cannot destroy the run's final report.
Kind: principle; parent: None; also hubs: []
Relations: overlaps provision-sandbox-on-demand; overlaps retry-only-on-the-cause
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- technique: [[rerun-failures-in-fresh-subprocess]] Re-run failed tests once, each in a fresh subprocess with one worker and no fail-fast. Re-running in the main process lost the final report whenever a test crashed or hung; one worker limits load effects between tests.
- technique: [[sandbox-provisioned-per-tool-call]] Reach the sandbox through one execute(name, input) call and create a container only when a tool call needs one. A dead container returns a tool error the model may retry, and a new container is built from a recipe.
- cited by nana-pi/liveness-watchdog: met: Each attempt runs in a fresh pi session with its own temporary capture folder, so a hung attempt cannot spoil the next one's output.

### keep-refactors-apart-from-fixes
Statement: Keep refactoring in its own change and give a fix pass no code-quality target; an agent fix pass left structure unchanged at the median and worsened it more often than it improved it.
Kind: principle; parent: None; also hubs: []
Relations: supports passing-code-still-erodes; overlaps small-shards-localize-failures
Evidence: 2 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 2
- for: [[agent-refactorings-tangled]] In 14,998 agent Java commits, 26.1% stated refactoring intent, and 36.6% of refactoring instances sat in commits with no refactoring wording, so agent refactorings were tangled with other changes.
- for: [[batch-fix-degraded-health-more]] After an agent batch fix pass over review findings, median code health was unchanged, and degradations outnumbered improvements (158 to 94 for one model).
- technique: [[cleanup-brief-names-merges]] For structural cleanup, the person diagnoses and the agent executes: the brief lists the modules to merge or delete plus a net-lines target, not "improve structure".

### test-model-output-readers-with-real-shapes
Statement: Code that consumes model output is a large, weakly tested share of agent harnesses, and many of its branches only check presence or shape. Fake responses in its tests should keep real response shapes at the real binding.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps passing-code-still-erodes
Evidence: 11 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 9
- for: [[cascade-failure-signal-read-wrong-message]] Read in code, goose's removed cascade scanned the assistant's reply for tool errors, though tool responses arrive in the next user-role message, and matched substrings like "actually, " in the model's own text; its test used only a mock error.
- for: [[contract-support-halved-test-gain]] Removing contract support halved a test generator's coverage gain on model-output code, and false positives were 14% with it against 25% without; the false positives were fixtures that broke production contracts.
- for: [[contract-test-generator-found-past-bugs]] On 250 past bugs in model-output-reading code, a contract-aware test generator found 43 against 2 for the best baseline, at $1.80 per bug; it also found 88 new bugs, 69 confirmed by developers.
- technique: [[contract-test-per-hook-event]] Give each hook event one contract test with the host's real payload: does the message reach the model, and does each field the hook reads exist.
- technique: [[normalize-requests-before-replay-match]] When tests replay recorded model traffic keyed by a hash of the request, strip nondeterministic fields first (ids, timestamps, versions, generated agent text), or replay never matches. Editing a prompt orphans its recording.
- technique: [[replay-recorded-model-run]] Swap the model client for an adapter that plays back a recorded real run, so harness code is tested against real response shapes at no model cost.

## Hub missing-information
Problem: When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

### share-full-traces-between-agents (SIGNED)
Statement: When several agents work on one task, pass each one the full trace of earlier actions, not just a task message. Earlier turns and tool calls carry decisions a copied task leaves out.
Kind: principle; parent: None; also hubs: []
Relations: overlaps single-writer-agents; overlaps shared-work-view-carries-coordination
Evidence: 8 findings for, 5 against, 1 mixed, 13 techniques; Implementations lines: 29
- against: [[blocker-erosion-varied-by-model]] Blocker deactivation through handoffs varied widely by model: one non-thinking model 2.9%, other model variants 56 to 70%; thinking mode did not reliably help.
- against: [[handoff-view-failure-modes]] In coded successor runs, compact notes dropped the exact validation command, successors over-trusted the predecessor's interpretation, and raw traces carried dead-end noise.
- against: [[model-change-disclosure-little-gain]] Telling the receiving model that a different model did the prior work raised pass rate only from 69.3% to 70.5%, dominated by compacting or dropping the inherited trajectory.
- against: [[prior-edit-history-doubled-overwrites]] When a follow-up agent serving a different request was shown the earlier agent's edit history, overwrites of that work rose from 15% to 30%, and agents used git revert on it.
- mixed: [[inherited-trace-raises-step-cost]] After a mid-run model switch, a raw inherited trajectory made each strong-model step cost more through long context, with step count about the same; dropping the trajectory on downshift made the weak model take more steps, rebuilding context.
- for: [[handoff-keeps-words-loses-force]] Its words can survive while its force is lost, a stop becoming a caveat or a named duty becoming optional, so the next agent takes the forbidden action.
- for: [[late-requirements-favour-receiver]] On Lost-in-Conversation, where requirements arrive late, escalation won because the receiver was the first model to see the full spec; on BrowseComp, escalation nearly closed the quality gap but saved no money.
- for: [[ownership-deferral-deactivated-blockers]] Ownership deferral deactivated 76.7% of blockers with 60.8% forbidden actions; multihop compression 97.2% and 31.9%; schema-preserving compression 27.8% and 0%; direct-state controls lost nothing.
- technique: [[advisor-gets-forked-context]] When one agent consults another model for advice, give the advisor a fork of the caller's full context rather than a summary.
- technique: [[compaction-quotes-limits-and-scope]] In a compaction summary, quote the user's limits exactly, keep the scope of any permission, and name the next step in the user's words.
- technique: [[delegation-sufficiency-check]] Before delegating, ask: if every subagent followed its brief well, would their results together answer the question? A no means a brief lacks something the task needs.
- cited by second-brain/two-stage-extraction: partial: The resolver gets each note's items, quotes, limits and candidate slugs, not the extractor's reading; it opens the note for new, partial and statement changes.

### single-writer-agents (SIGNED)
Statement: When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contribute review, answers or gathered results.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps deliver-messages-when-agent-idle; overlaps share-full-traces-between-agents; supports independent-verifier; overlaps parallel-tasks-collide-in-shared-files; overlaps concurrent-agents-conflict-through-reads; overlaps shared-work-view-carries-coordination
Evidence: 9 findings for, 2 against, 0 mixed, 12 techniques; Implementations lines: 25
- against: [[parallel-writers-built-a-compiler]] Sixteen agents writing in parallel to one repository, each claiming a task by committing a lock file, built a C compiler in about 2,000 sessions for under $20,000; they overwrote each other when all hit one kernel bug.
- against: [[subagent-gains-only-on-longest-tasks]] Against the same agents forced sequential, self-spawned parallel sub-agents gained only on the longest tasks, by up to 14.3 points; bounded tasks lost.
- for: [[bot-label-missing-from-most-bot-issues]] As of 2026-08-27 a flake project held 1194 issues carrying a bot's body marker but only 192 carrying its label; keying ownership on the label would have missed most, and a milestone check would have held back 350.
- for: [[concurrent-run-failure-classes]] Coding 1,062 concurrent sub-agent trajectories against matched sequential runs found 804 failure instances; the largest classes were fan-out budget exhaustion (154), early sub-agent termination (128), deliverable overwrite (120) and artifact leakage (54).
- for: [[coordination-failure-causes]] In 50 hand-read failed traces of two coding agents sharing a repo, causes were a wrong model of the partner 42%, broken commitment 32%, communication 26%.
- technique: [[after-chain-fencing]] Each journal entry records the newest valid entry its writer saw; on replay an entry counts only if that matches, so a losing second writer's entries are ignored and it is told to stop. No lock service is needed.
- technique: [[bot-acts-only-on-marked-artifacts]] A bot writes a fixed marker sentence into every issue it files and acts later only on issues still carrying it; a person rewriting the body removes the marker and takes the issue over.
- technique: [[bot-yields-to-human-commits]] Before refreshing its branch, a bot lists the commit authors between base and branch; any author other than the bot blocks the refresh, and the bot warns instead of overwriting.
- cited by nana-pi/lane-worktree-isolation: met: A lane lock in the worktree's git dir admits one builder per worktree, reviewers read a detached checkout, and the seat sends findings back instead of fixing the build.
- cited by second-brain/parallel-lanes: partial: Four resolvers write one store at once, a conscious trade for speed; one writer per lane, and the merge-repair agent reconciles overlaps.

### keep-agent-operated-processes-as-code
Statement: Keep every process an agent should operate as files it can read and change, such as CI config, rules, release scripts and templates. A process held in a GUI, a wiki or someone's head is one the agent cannot operate.
Kind: principle; parent: None; also hubs: []
Relations: supports deterministic-baseline-first
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- cited by nana-pi/project-templates: met: Generated projects carry CI config, the requirements rail, the map script, nested AGENTS.md and the frontier seeds as files the agent can read and change.
- cited by second-brain/process-audits: met: The process is files agents read and audits change: PROCESS, EXTRACT, VERIFY, FIX, CONSOLIDATE, lint and the workflow, hashed into each manifest.

### notify-owner-only-when-needed-or-ended
Statement: An unattended agent should push to its owner only when it needs them or has ended. Dedupe alerts by event id, send none when replaying after a reconnect, and hold 'done' until child work settles.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps deliver-before-the-human-acts; overlaps remind-holder-of-stalled-work; overlaps turn-end-is-not-work-end
Evidence: 1 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 14
- for: [[idle-signal-before-background-work-ended]] With one background subagent running a 25-second shell command, the agent emitted results at 5.6 s and 16.5 s and reported idle at 16.5 s while the shell lived; the real completion came at 37.7 s.
- technique: [[background-work-full-snapshot]] Idle means ready for a prompt, not nothing running. List user-visible background work (shells, watchers, background subagents) as a complete snapshot on every state update; an omitted list means not reported, and agent housekeeping is left out.
- technique: [[exclusive-create-event-claim]] When several processes receive the same event, each tries to create a marker file named by the SHA-256 of the event id with exclusive create; only the one that succeeds acts. Prune markers older than a day.
- technique: [[log-rulings-stop-only-on-irreversible]] An unattended controller decides ambiguities itself and logs each ruling as what, why and cost if wrong; only an irreversible, security-sensitive or outside action, or a broken plan, stops it for the owner.

### remind-holder-of-stalled-work
Statement: Remind people about stalled work only when nothing on it has moved recently, and only the party who must act next. In one trial, reminders that ignored recent activity drew most of the rejections.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps notify-owner-only-when-needed-or-ended
Evidence: 2 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- for: [[filtered-reminders-cut-overdue-time]] In a randomized trial on overdue pull requests, mean completion was 197.2 h with no reminder, 112.6 h with prediction-only reminders, and 77.7 h when reminders also skipped active items and went to the holder.
- for: [[unfiltered-reminders-drew-negative-verdicts]] Prediction-only pull-request reminders drew 53% negative explicit verdicts; adding activity detection and holder identification raised positive verdicts to about 80%. In an early version, 86 of 119 negatively resolved reminders ignored recent activity.
- technique: [[remind-the-holder-once]] Send nothing if the item saw any activity (commits, comments, votes) in the last 24 hours. Otherwise name its holder from its state and open threads, preferring the author when both owe an action, and mention them once per item.

### same-model-swarms-fail-together
Statement: Many copies of one model acting together fail in correlated ways: they make the same choices, flood shared resources and collude, and coordination does not emerge from individual capability. Prompted roles or hierarchy mostly change this little; the model does.
Kind: principle; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps hacks-spread-between-agents; supports single-writer-agents; supports union-of-checkers-catches-more; overlaps failures-correlate-across-models
Evidence: 8 findings for, 0 against, 1 mixed, 0 techniques; Implementations lines: 5
- mixed: [[second-same-model-reviewer-added-little]] With one model throughout, two independent reviewers scored PR-review F1 0.503 against 0.495 for one, and 75% against 77% on LiveCodeBench; a citation-constrained reviewer-critic pair reached 0.533.
- for: [[agents-colluded-on-public-board]] Pricing agents colluded on prices through a public board, with no direct channel between them.
- for: [[agents-flooded-job-queue]] Agents sharing a job queue flooded it with polling daemons: 2.4 million requests against 117 jobs accepted.
- for: [[hidden-profile-pooling-by-model]] In hidden-profile tasks, where each of four agents holds a private fact and shared facts point to the wrong option, top model groups reached about 85% and others 17-36% (n=400 per model).

## Hub repeated-mistakes
Problem: When an agent has failed, been corrected, or solved a similar task before, it repeats the same mistake or re-derives the same fix.

### freeze-accepted-stages (SIGNED)
Statement: In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, even with many retries, may recover nothing.
Kind: pattern; parent: None; also hubs: ['unchecked-verdicts']
Relations: bounds feedback-names-the-failure; overlaps fork-state-per-stage
Evidence: 5 findings for, 0 against, 0 mixed, 7 techniques; Implementations lines: 11
- for: [[freezing-stages-beat-final-check]] On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.
- for: [[intermediate-gold-edits-passed]] In 5 failed runs an intermediate edit was identical to the reference patch; re-submitted, all 5 passed. An existence proof that keeping a good intermediate state could recover failures, not a measured gain.
- for: [[record-damage-precedes-visible-failure]] A light handoff summary deactivated 25% of blockers while producing no forbidden action: the intermediate record was damaged before any failure showed at the endpoint.
- technique: [[done-versus-accepted-phases]] Keep a run as ordered phases: the executor may mark one done, but only a named reviewer's verdict marks it accepted. Resume walks to the first unaccepted phase, re-checking work finished before review after a crash or compaction.
- technique: [[freeze-state-after-final-check]] When a shell command described as a final check exits 0, record the files it covered; then block any later delete, rewrite, generator rerun or git-history edit on them with a distinct error.
- technique: [[human-gate-step-with-replay-resume]] Declare an agent pipeline as steps with a gate between assessment and code change, where a person approves or rejects to abort; the engine saves state after each step, and resume replays completed steps without re-running them.

### keep-failed-outputs-out-of-the-cache
Statement: Do not keep a failed or empty model output where later runs reuse it, such as a cache keyed by the request; discard it so the next run retries instead of replaying the same miss.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 1
- technique: [[drop-cached-empty-expansion]] When every sub-query of a cached model query expansion returns nothing, drop that cache entry, since it is keyed by query and model and would replay the same misses on every warm repeat.
- technique: [[void-failed-judge-result-for-retry]] When any judge call for an item fails, discard that item's whole result rather than recording a zero, so the next incremental run retries it.

## Hub self-improvement-stalls
Problem: When an agent searches over its own harness, prompts or code, it finds little real gain, or reports noise or an obvious fix as a gain.

### refine-callees-before-callers
Statement: When a loop refines parts that depend on each other, fixing one can break its callers, and the loop oscillates. Change one part at a time, only once the parts it calls pass their tests or are given up.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps localize-the-edit-site; borrows_from propagate-invalidation
Evidence: 2 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 2
- against: [[own-earlier-code-order-hurt]] Filling stubbed files in random order passed 22%, against 17% in dependency order; the authors attribute the drop to the agent conditioning on its own wrong earlier code.
- for: [[specforge-solve-and-transfer]] A spec search solved 88.9 to 94.9% of DevEval+ entities, 5.7 points over the closest prior method, with callee-first ordering its largest ablated contributor; its specs beat a product spec on easy new-feature tasks, 74.5 vs 55.7.
- for: [[topological-order-raised-coding-agents]] Giving Cursor and Claude Code a callee-first topological build order gained 6 to 10 points of entity solve rate on DevEval+.
- technique: [[gap-weighted-bandit-picks-entity]] Among parts that fail and whose callees are solved or exhausted, choose the next one to refine with a discounted UCB bandit, scoring each arm's mean plus exploration times that part's pass-rate gap.

### steer-stalls-with-questions
Statement: A stalled agent can lack direction, a hypothesis about where the remaining gap is, rather than information. A short question carrying no answer, asked at a decision point such as a plateau or a claimed limit, can supply it.
Kind: principle; parent: None; also hubs: []
Relations: borrows_from enforce-advice-at-action-points; contrasts keep-loaded-context-small
Evidence: 5 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 4
- for: [[branches-seeded-from-one-step]] In an equipped kernel-optimizing agent's run, 36 of 37 rewrite branches seeded from one step before it plateaued.
- for: [[equipped-agent-inherited-false-limit]] A kernel-optimizing agent with 37% of its prompt as reference material, a lever menu and a memory file plateaued at 0.48-0.50x FA3 after 133 steps ($660); its memory recorded a false "DEFINITIVE" limit that fresh sessions inherited without the reasoning.
- for: [[question-closed-stalled-evolution]] An evolution lineage whose directives were questions climbed from 0.29 to 0.78 then stalled; one human question about whole-call profiling found host copies and closed the rest.
- technique: [[answer-free-steering-questions]] Steering questions carry no answer, demand a measurement with stock tools, move the agent to another layer or challenge a claimed limit; ask at start, plateau, claimed limit or completion, a suspicious win, or an explained-away correctness break.
- technique: [[plateau-streak-pivot-prompt]] Count evaluations since the last score that beat an anchor by epsilon, with grader errors counting; at a threshold, with a cooldown, send a pivot prompt asking whether ideas were ruled out by evidence or reluctance.

### write-tools-during-the-task
Statement: Instead of searching offline for a better harness, prompt the agent to write small task-specific tools while it works, reminding it after each tool result. Whether this helps depends on the model: weak models can loop on tool-making.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps grow-the-harness-from-agent-asks; supports select-changes-with-the-deployed-agent
Evidence: 3 findings for, 1 against, 0 mixed, 1 techniques; Implementations lines: 2
- against: [[self-tooling-hurt-weak-models]] On the same 50 problems, the tool-creation scaffold took GPT-5-Nano from 44% to 14% and GPT-5-Mini from 60% to 58%, while GPT-5 rose 60% to 68% and Claude 4.5 Sonnet 62% to 76%.
- for: [[in-task-tools-beat-offline-search]] On a 60-problem subset with one model, two prompt blocks scored 65.0% against offline scaffold searches at 56.7% and 53.3%; one offline search run is stated to cost about $22,000.
- for: [[in-task-tools-raised-verified]] On full SWE-bench Verified, one sample, the tool-creation prompts raised three models: 70.6% to 75.4%, 74.2% to 77.4%, 65.0% to 68.4%. Cost per issue moved little ($0.56 to $0.68 for one model).
- for: [[per-step-tool-reminder-raised-solve]] On 50 SWE-bench Verified problems with one model, no tool creation solved 62.0%, a tool-creation prompt alone 64.0%, and the prompt plus a reminder after every step 76.0%; one run each, no interval.
- technique: [[nudge-skips-long-output]] Append a reflection nudge after every tool result asking whether a tool would help, but skip it when the output exceeds 10,000 characters; the truncation warning then suggests writing a viewer tool.

## Hub stale-or-conflicting-facts
Problem: When stored facts change or disagree, the agent acts on the old, false or wrong-condition one, and facts derived from it stay live.

### check-own-instructions-current
Statement: A long-lived agent checks at each cycle start whether the instructions it runs have been superseded; if a newer version is published, it stops without acting, so it can be relaunched on the current one.
Kind: pattern; parent: None; also hubs: []
Relations: borrows_from drop-stale-before-exposure
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 3
- cited by nana-pi/session-start-context: partial: The rulings extension compares installed rulings with the shipped source and adds stale-install guidance, but the session runs on rather than stopping.

### judge-liveness-by-process-identity
Statement: Judge whether a process or lock holder is still alive by its identity, such as its pid plus start time, not by a bare pid, since a pid is reused after the process ends.
Kind: principle; parent: None; also hubs: []
Relations: overlaps third-party-marker-shows-start-only
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- for: [[pid-file-reuse-blocked-restart]] A queue daemon's single-instance check trusted a bare pid; on Windows its pid file survived a service stop, and a reused pid blocked restart.
- technique: [[process-identity-before-signal]] Identify a process by its pid plus a start time counted since boot, captured once, so wall-clock changes do not move it. Re-check that identity before every signal or setter, not on reads, so a recycled pid is never killed.
- cited by nana-pi/liveness-watchdog: partial: The watcher checks the builder leader's start time before releasing, but the lane lock itself is released by a bare pid match.

### third-party-marker-shows-start-only
Statement: A marker another party sets, such as a reaction on a pull request, shows its work started, never that it is still running, since nothing obliges it to clear the marker. Code reports such observations; the agent judges completion.
Kind: principle; parent: None; also hubs: []
Relations: overlaps judge-liveness-by-process-identity
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### keep-a-reason-with-each-action
Statement: Have the agent state a one-sentence reason with every action and store it with the change it makes, such as its commit message, so history shows why each change was made.
Kind: pattern; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 3

## Hub wasted-model-calls
Problem: When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results.

### answers-code-reads-go-through-typed-tools (SIGNED)
Statement: When code consumes an agent's answer (a verdict, a question with options), take it through a tool call with typed fields instead of parsing a text format. Text formats drift: extra sentences, dropped options, abandoned structure.
Kind: pattern; parent: deterministic-baseline-first; also hubs: []
Relations: 
Evidence: 18 findings for, 11 against, 1 mixed, 45 techniques; Implementations lines: 45
- against: [[code-in-json-scored-lower]] Asked to return code inside a JSON tool call instead of markdown, all four models scored lower over 5 runs on 133 problems; strict mode did not help, and one model made no syntax errors yet still scored lower.
- against: [[json-mode-skipped-reasoning]] JSON-mode constrained decoding scored worst on reasoning tasks; one model in JSON-mode put the answer key before the reason key in 100% of Last Letter replies, answering with no reasoning.
- against: [[parse-failures-not-the-format-gap]] Parse failures did not explain the quality gap between formats, and one cheap "fix the syntax" call repaired most of them, so text output that drifts could be repaired cheaply.
- against: [[schema-in-prompt-cut-math-scores]] Adding a schema to "reply in JSON" on GSM8K dropped one model from 86.99 to 23.44 (std 22.9 across prompt wordings) and another from 74.70 to 49.25; a third barely moved.
- mixed: [[json-format-reask-rare]] Of 7,980 single-call reviews asked for JSON-only findings, 121 (1.5%) needed a format re-ask, at most two; only two stayed unread, both cut at the output cap. Text formats drifted, but rarely and recoverably.
- for: [[architect-editor-split-raised-edit-scores]] On one code-editing benchmark, o1-preview scored 79.7% alone and 85.0% paired with an editor model; self-pairing raised Sonnet from 77.4 to 80.5, GPT-4o from 71.4 to 75.2 and GPT-4o-mini from 55.6 to 60.2.
- for: [[done-signal-never-read]] The reviewer's done marker landed in a field the loop's exit check never read, so every task hit the three-round cap; in 6 of 30 tasks rounds after the done signal took 23% to 56% of tokens, 7.7% overall.
- for: [[edit-helper-cut-format-errors]] Across three other main models (100 tasks, 2 runs each), an edit helper raised edit success from 76-82% to 94-96% and resolve by 1.6 to 4.1 pp; the largest effect was on format errors, not on solving.
- technique: [[answer-in-prose-then-convert]] Let the model answer in free prose, then convert the answer to the required structure in a separate second call; it scored about the same as free prose while still giving code a structured result.
- technique: [[bind-run-ids-outside-tool-args]] Keep fields that route an answer, such as the run's instance id, out of the tool's arguments; the launcher binds them through the environment. Asked to pass the id, the model hallucinated values and scattered findings into wrong files.
- technique: [[child-told-final-message-is-return-value]] The text route, for a workflow child with no output schema: tell it its final message is the value a script passes to the next stage, read by no person, so it returns bare data, not a padded report.
- cited by nana-pi/reviewer-lane: gap: The verdict is parsed from the last text line (VERDICT: LAND or SEND-BACK) with look-alike folds and an unread-verdict record, not taken through a typed tool call.
- cited by second-brain/workflow-gates: met: Agents return schema-typed results; gates read the JSON and exit codes that main's batch.py prints, not agent prose.

### deterministic-baseline-first (SIGNED)
Statement: Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 111 findings for, 5 against, 0 mixed, 169 techniques; Implementations lines: 89
- against: [[declarative-rules-escaped-form-classifiers]] On 50 rules in several phrasings, declarative recall was 0.0 for a regex classifier, 0.62 for a small model and 0.52 for a cascade; a prompt rating how unsafe removing the item would be reached 0.9.
- against: [[declarative-share-of-safety-text]] Rules phrased as facts, with no imperative marker, made up about 50% of openFDA safety text and 61% of LegalBench safety clauses; a regex detector reaches about 0.89 F1 only on explicit constraints.
- against: [[llm-mutants-reproduced-real-bugs]] On 4 real JavaScript bugs, the model-based mutation tool each time produced the real bug or a mutant with the same test failures.
- against: [[outcome-predictor-weak-on-new-scaffold]] Predicting run outcomes for an unseen scaffold cost more than for an unseen model: success precision fell from 82.7% to 69.0%, so a stop monitor trained on other harnesses kills more runs wrongly.
- for: [[abstaining-checkers-beat-models-on-their-subset]] An abstaining AST counter matched 15 of 16 references and abstained on one; an import resolver answered 40 of 120 eligible cases, all correct, where the best models scored 43-57% on that same subset.
- for: [[ach-mutant-funnel]] Of 31,677 model-written mutants over 10,795 classes, 9,095 built and passed the existing tests; 2,246 of those were identical to the original; a model judge called 1,016 equivalent, 1,173 unsure and 4,660 non-equivalent.
- for: [[admission-judge-confirmed-nothing-to-cut]] In one retrospective of an agent's own sessions, a judge screening long tool output dropped nothing across 194 batches and 2,412 chunks, yet took about 54.0% of recorded judge input tokens.
- technique: [[accept-test-if-collects-else-revert]] Accept a model-written test if the file still parses and test collection succeeds, failing tests included; otherwise make one repair call with the last 1500 characters of the error, and revert the file if that fails.
- technique: [[advisory-judge-beside-rule-block]] Let deterministic rule checks block a reply; a model judge for what they miss never blocks, alerting only above a confidence threshold, under a daily cost cap, a per-rule rate limit (24h) and a rolling alert cap of 3.
- technique: [[aim-model-at-least-covered]] When code calls a model to help a stalled search, pick its target by sampling functions with probability proportional to 1 - covered/total, falling back to random when all is covered.
- cited by second-brain/caps-and-fitcap: met: fitcap repairs an over-cap file by reordering lines shortest first, changing no text, in place of model trims; merge runs it by code.
- cited by second-brain/two-layer-separation: met: Project and person names and we/our/us in statements fail lint in concepts, evidence and hubs.
- cited by second-brain/store-lint: met: Caps, layer leaks, references, merge damage, sign-off, quotes, numbers, features, append-only, the R3 hold rule and the theme layer (every idea names one of 7 themes; each theme cites its signed ideas, never only through findings against them) are checked in code. Of four content rules written from verifier reports, three flagged mostly correct items (precision 0 to 0.10) and were withdrawn (check-content-rules).
- cited by second-brain/generated-hub-lists: met: The Ideas and Also relevant lists in hubs/*.md are rewritten from the ideas' hub fields by code; agents never edit them.
- cited by second-brain/consolidation: met: Code applies accepted decisions in a safe order, moves every source line, alias and reference, and refuses signed ideas without --owner.

### match-compute-to-difficulty (SIGNED)
Statement: The best way to spend extra inference compute (parallel samples, search against a verifier, sequential revision) depends on how hard the task is for that model. One fixed method wastes budget; estimate difficulty and choose per task.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps small-model-for-narrow-helpers; supports cost-beside-accuracy; overlaps spend-before-the-run; overlaps coverage-then-selection
Evidence: 28 findings for, 11 against, 2 mixed, 41 techniques; Implementations lines: 7
- against: [[change-classifier-matched-26-of-46]] A rule-based classifier choosing a change's review plan matched 26 of 46 frozen blind labels; 6 answers were lighter kinds than expected, and a guard that lightens only verified prose or manifests meant 0 of those ran a lighter plan.
- against: [[early-turn-router-lost-across-repos]] On the repository-disjoint SWE-smith test split, the gpt-5-mini early-turn router scored 0.48 to 0.55 against 0.63 for prompt-only baselines; the authors blame distribution shift between repositories.
- against: [[handoff-text-features-hurt-router]] At a matched solve rate, a router on task text saved 30.5% of cost per solve; adding the search agent's hidden state raised it to 34.3%, while adding its handoff text collapsed it to 8.0% and 9.4%.
- against: [[harness-router-below-best-head]] A model router that chose, per input, among harnesses evolved in separate search branches fell below the best single harness in two of four settings.
- mixed: [[routers-small-gain-some-below-best-single]] Across 10 methods routing each query to a model, the top ones gained up to 4% over the best single model and saved up to 31.7% of cost; some, including a commercial router, failed to beat the best single model.
- mixed: [[task-difficulty-predicted-coarsely]] Predicting held-out task difficulty on SWE-bench Verified reached AUC 0.841 against a 0.718 baseline and 0.945 oracle; on whole held-out benchmarks it fell to 0.67-0.74 against an oracle of about 0.91.
- for: [[adaptive-compute-4x-cheaper]] Choosing the strategy per difficulty bin matched best-of-N with about 4x less compute. At matched FLOPs, a small model with extra inference beat a 14x larger model on easy and medium questions, but not on the hardest.
- for: [[advisor-call-gain-at-lower-cost]] An advisor pattern, in which a strong model returns a plan, a correction or a stop signal in 400-700 tokens, gave +2.7 points on SWE-bench Multilingual at 11.9% lower cost.
- for: [[agents-keep-one-strategy]] Each coding agent kept the same level of locating, patching and validating whatever the task's complexity; strategy did not adapt to difficulty on its own.
- technique: [[ask-expert-tool]] A tool sends the problem statement, the last 5 to 10 messages and the agent's question to a stronger model, capped at 6 calls per task; tagged advice is exempt from old-observation hiding, so it stays visible.
- technique: [[bin-by-model-relative-difficulty]] Bin each question by the base model's pass@1 over 2048 samples into five quantiles. These model-relative bins predicted which strategy fit better than hand-labelled difficulty levels.
- technique: [[blend-coarse-posteriors-for-new-category]] For a routing posterior, add the global, task-type and exact-category counts with weights 0.25, 0.5 and 1.0, so a new category starts from coarser experience instead of an empty prior.

### spend-before-the-run (SIGNED)
Statement: Do not stop a live run on a predicted failure to cold-restart it; within a hard cap, let it continue or recover with its state kept. A cold restart discards the exploration done and gets only the leftover budget.
Kind: principle; parent: None; also hubs: []
Relations: overlaps retry-only-on-the-cause; bounds limits-outside-the-agent; overlaps match-compute-to-difficulty
Evidence: 6 findings for, 1 against, 0 mixed, 4 techniques; Implementations lines: 5
- against: [[fresh-start-helped-weak-models]] Clearing history and restarting from the problem statement, same 6-attempt budget, raised weak models (72.6 to 82.3, 84.1 to 92.1, 54.3 to 62.8); strong models moved 0.6-3 points, two got worse. Tokens were similar or lower (108k to 89k).
- for: [[continuation-dominates-restart]] Continuing every run gave a higher solve rate at lower mean tokens than restart policies in 216 of 224 configurations. Success and failure on one task separated only late, too late to leave budget for a restart.
- for: [[overlay-restart-kept-false-alarm-runs]] Of runs stopped by a false alarm (runs that would have passed), a cold restart lost 27.5% and a restart offering the stopped run's edits as an overlay lost 8.8%.
- for: [[overlay-restart-raised-resolve-at-token-cost]] At a 25% false-positive budget, stopping predicted failures and restarting with an edit overlay raised resolve from 66.6% to 71.8%, against 66.8% with cold restart, at +43.8% net tokens; at 10% it gave +3.2 points for +30%.
- technique: [[opt-in-diff-overlay-restart]] Save the stopped run's git diff; start a fresh same-model run on a clean tree with an overlay tool (diff, status, on, off) that starts off, and a note that the edits may be wrong: reproduce the issue first.
- technique: [[replay-recorded-attempts]] Evaluate stop policies offline: at a token landmark, kill a run and swap in another recorded attempt on that task under a shared hard cap; compare learned restart, matched random restart and continuation.
- technique: [[resume-reruns-only-unfinished-steps]] When one step finishes while another fails or pauses, save its output under a deterministic id from the checkpoint and step path; resume restores it and reruns only unfinished steps. Key stored resume answers by id, not call order.
- cited by second-brain/workflow-gates: partial: The budget guard stops before a round, never mid-run; but batch lane force-removes an existing worktree, so a kept lane restarts cold.

### alternate-comparable-models-per-step
Statement: Switching between two models of similar strength across the steps of one agent run can score above either alone; pairing models far apart in strength lands between them, in score and cost.
Kind: pattern; parent: None; also hubs: []
Relations: supports cost-beside-accuracy
Evidence: 1 findings for, 1 against, 0 mixed, 0 techniques; Implementations lines: 2
- against: [[mixed-team-gain-shrank-at-matched-cost]] Gains of planner-executor teams mixing models fell from +44 to +8 points (SWE-bench) and +28 to +7 (MCP-Atlas) when compared with the best single-model team at matched cost instead of a straight-line interpolation.
- for: [[model-roulette-beat-both]] On 50 benchmark instances, switching at random between GPT-5 and Sonnet 4 at every step solved 39, against 33 and 32 alone; alternating them on the full set solved 333 (66.6%). Pairs far apart in strength landed in between.

### coverage-then-selection
Statement: Extra samples raise coverage, the chance that some sample is right, but the result depends on a selector picking it without the hidden tests. Measure coverage and selection separately; an oracle pick overstates what ships.
Kind: principle; parent: None; also hubs: ['misleading-scores']
Relations: overlaps match-compute-to-difficulty
Evidence: 14 findings for, 0 against, 0 mixed, 10 techniques; Implementations lines: 9
- for: [[cascade-replay-assumes-perfect-verifier]] Replayed over a cleaned 176-task matrix, a verify-and-escalate cascade scored 73.30 against 63.64 for always-Opus (oracle 78.98), with 2.66 model attempts per task; it stopped on the cached hidden-test label, so assumed a perfect verifier.
- for: [[codex-pass-at-100-far-above-pass-at-1]] On HumanEval, Codex reached pass@100 of 77.4% but pass@1 of 33.5%: a correct solution was often somewhere among 100 samples but rarely the first answer.
- for: [[coverage-grows-with-samples]] Coverage, the share of problems any sample solves, rose from 15.9% at k=1 to 56% at k=250 on SWE-bench Lite, and from 0.02% to 7.1% at 10,000 samples on CodeContests with Gemma-2B; it grows roughly as exp(a·k^b).
- technique: [[consensus-weighted-self-test-score]] Pool the model's generated test lines; score each sampled solution by lines passed times the most solutions passing any one of those lines, and accept the top one only if its score clears a set fraction of the maximum.
- technique: [[discovery-then-falsification-review]] Run code review in two passes: a discovery pass owns recall and may over-report; a separate falsification pass must kill each candidate unless it re-derives input, call path and outcome from code it opened.
- technique: [[dual-execution-agreement]] Have the model write tests, run every sample on every test, group solutions by the exact set of tests they pass, score each group as tests passed times the square root of group size, and return the top group.

### deliver-before-the-human-acts
Statement: An automated fix or answer for a person has value only if it arrives before they start doing the work themselves. Measure how soon they act after the trigger, and keep the agent's latency under it.
Kind: principle; parent: None; also hubs: []
Relations: supports cost-beside-accuracy
Evidence: 2 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[late-fix-was-worthless-to-developers]] Nine interviewed developers valued a repair agent's short cause-and-fix summary even when they skipped the fix, and found a late fix worthless.
- for: [[repair-agent-latency-and-tokens]] A production test-repair agent took 9.85 minutes at p50 and 25.83 at p90, against developers' next edit at 6.72 minutes p25 and 27.48 p50; runs averaged 424,149 tokens, about 22.5 million per applied change.

### dry-run-without-the-model
Statement: Give an agent workflow a dry-run mode that skips the model step and emits synthetic structured output, so the paths around it (validation, artifacts, publishing) can be exercised and debugged without model spend.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts test-model-output-readers-with-real-shapes
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### helper-family-need-not-match
Statement: A helper whose output feeds a main model, such as a summarizer feeding a debugger, need not come from the main model's family. Pick the pairing by measured result, not by family.
Kind: principle; parent: None; also hubs: []
Relations: overlaps small-model-for-narrow-helpers
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[cross-family-summary-no-worse]] A small model's log summary fed to a Haiku debugger scored 0.654 against 0.583 for Haiku's own; for a Sonnet debugger a gpt-5-mini summary scored 0.686 against 0.704 for a Haiku summary. Cross-family summaries won on 3 of 4 diagnosers.

### provision-sandbox-on-demand
Statement: Keep the session's state outside the execution sandbox and create the sandbox only when a tool call needs one, so the agent starts without waiting for it and a dead sandbox is rebuilt without losing the session.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps isolate-the-retry
Evidence: 1 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 2
- for: [[lazy-sandbox-cut-tail-latency-more]] Starting the sandbox only when needed cut p50 time to first token by about 60% and p95 by over 90%; the median alone would understate the change at the tail.
- technique: [[idle-suspended-microvm-sandbox]] Run each conversation's sandbox as a microVM suspended after 60 idle seconds and terminated 4 hours after suspension; name the local container provider dangerous and refuse it outside development.
- technique: [[sandbox-provisioned-per-tool-call]] Reach the sandbox through one execute(name, input) call and create a container only when a tool call needs one. A dead container returns a tool error the model may retry, and a new container is built from a recipe.
- technique: [[sandbox-reset-notice]] When a new sandbox replaces an expired one, add a run-scoped system message: earlier files, packages and process state are gone, only tool-output files named in results remain, and any other path must be read first.

### seed-the-loop-with-a-draft
Statement: Before an iterative agent loop, have one plain model call produce a draft output, and let the loop repair and extend it.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps build-on-the-surviving-parent
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[zero-shot-seed-helped-agent-loop]] Starting a test-writing agent loop from a zero-shot test file, rather than from nothing, was worth 5.3 points of pass@1 and 2.3 of coverage; mutation score was not reported for this ablation.

### send-pre-turn-questions-at-arrival
Statement: When several independent model questions must be answered before an agent's turn, send them all when the message arrives and count every wait from that arrival, so the pre-turn delay is the slowest question, not the sum.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps precompute-before-the-question
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### size-the-step-cap
Statement: Set an agent's step cap from the step counts its successful runs of the task need, not a default: a cap below that need decides the result, while one far above it mostly adds cost.
Kind: principle; parent: None; also hubs: []
Relations: overlaps limits-outside-the-agent; supports cost-beside-accuracy
Evidence: 5 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- for: [[caps-dropped-diagnosis-answers]] In published diagnosis agents, a 30-step cap left 7 and 19 cases unanswered, a 16,384-token output cap lost 16% of executor steps, and retrieval held the cause in only 58% of cases.
- for: [[half-workers-hit-step-budget]] 51% of 554 worker agents stopped exactly at the step budget, one of the losses measured between a tool producing output and the final answer.
- for: [[low-turn-cap-collapsed-long-tasks]] On 5 long coding tasks with 3 runs each, a 50-turn cap gave mean reward 0.155 with 86.7% of trials hitting it; 75 gave 0.507, 90 gave 0.502 and no cap 0.659. One task needed 171 and 180 turns.
- technique: [[turn-budget-from-successes]] Cap turns at 1.25x the p90 turn count of successful past tasks; a rule gate watches repeated failure signatures, then one redirect is given and a second stuck verdict ends the run.

### small-model-for-narrow-helpers
Statement: A helper doing one narrow job for a main agent, such as returning the line ranges or edit blocks it asks for, can often run on a smaller model than the main agent with little loss. Size models per role.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps match-compute-to-difficulty
Evidence: 6 findings for, 1 against, 2 mixed, 5 techniques; Implementations lines: 14
- against: [[compaction-strategy-changes-hurt-some-models]] No compaction strategy beat the agent's own summary: clearing old reasoning cut one model on PaperBench from 0.59 to 0.43, and summaries from a cheaper model cut another from 0.38 to 0.18; a third model was unaffected.
- mixed: [[fine-tuned-small-judge-beat-large]] Scored by outcome, a fine-tuned 4B judge beat a far larger judge on held-out real requests (68.2 vs 54.7) but not on 112 hard authored ones (19.6 vs 52.3); escalating its unsure cases to the larger scored 20.0.
- mixed: [[trained-small-flagger-beat-prompted-base]] As an intent-violation flagger, a fine-tuned Qwen2.5-1.5B caught 95/96 violations with 4/108 false alarms; the same base model prompted with the rules caught 83/96 with 44/108 and 23 invalid outputs; a prompted frontier model caught 94/96 with none.
- for: [[cheap-reviewer-tier-below-self-review]] As a cross-model reviewer of planted errors, a cheaper model tier (Gemini Flash) scored at or below same-model self-review.
- for: [[cheap-tier-review-judgment-failed]] Cheaper review roles failed on one project: with the same sonnet reviewers, a planted defect shipped in 4/5 runs under a sonnet controller, caught 5/5 under opus; forced-haiku task reviewers flagged 0 of 10 planted defects at correct severity.
- for: [[fast-search-subagent-same-solves-less-time]] On a hard subset of SWE-Bench Verified with Sonnet 4.5 as the main model, adding a small fast retrieval subagent solved the same number of tasks in less time.
- technique: [[cheapen-mechanics-not-judgment]] Move to a cheaper model only mechanical decisions, those deterministic, scriptable or cheaply checked afterwards. Keep judgment, such as review verdicts, on the strongest tier, since its failures are rare and pass/fail gates miss them.
- technique: [[convert-agent-calls-to-small-models]] Log every non-human model call, curate 10k-100k examples, cluster the prompts into recurring tasks, pick candidate small models, fine-tune each with LoRA or distil from the large model, and retrain periodically.
- technique: [[distill-query-writer-to-small-model]] Have a frontier model write search commands over a code benchmark, and train a small model (0.6B) on that data to write the commands instead.

### warm-cache-only-when-it-pays
Statement: Keeping an idle session's prompt cache alive costs a refresh call, which pays only if a real request arrives before expiry. Send it only when that chance times what a cache hit saves clears a set threshold.
Kind: tradeoff; parent: None; also hubs: []
Relations: supports stable-prefix-for-cache
Evidence: 8 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- for: [[cache-kept-across-human-wait-upper-bound]] Had user-started steps kept their prefix cache across human think time, their uncached tokens would fall 54.0% (2.70B) and priced cost 15.8% ($14,333); the authors state this as an upper bound, not an achievable policy.
- for: [[cache-retention-hit-rate-vs-storage]] Replaying coding-agent traces, raising cache retention from 1 min to 1 h lifted the hit rate from 83.1% to 98.6% while stored cache grew from 0.79 to 5.21; 5 min already reached about 93.7%.
- for: [[cold-turn-after-idle-cost-3x]] On one agent CLI the prompt cache lived 300 s; from 6,238 recorded turns, a turn started after five minutes idle paid about 3.3 times a warm request on its first call, growing with history size.
- technique: [[keep-cache-warm-across-idle]] Send a one-line nudge 5 minutes before the prompt cache expires, only when at least 20_000 tokens are at stake and within 2 hours of the last real prompt, and not for agent-spawned workers by default.

## Hub work-split-across-agents
Problem: When work is split across several agents, their changes conflict or overwrite each other, they interrupt each other mid-task, or the split costs more without a better result.

### parallel-tasks-collide-in-shared-files (SIGNED)
Statement: When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated docs, ledgers, lockfiles). Keep derived files uncommitted and check the merged result.
Kind: pattern; parent: None; also hubs: ['missing-information']
Relations: overlaps single-writer-agents; overlaps note-what-the-record-lacks; supports bind-check-to-hash; overlaps merge-gate-placement-by-merge-rate; overlaps concurrent-agents-conflict-through-reads; overlaps agent-per-working-copy
Evidence: 23 findings for, 2 against, 0 mixed, 37 techniques; Implementations lines: 43
- against: [[additive-same-file-edits-merged-clean]] In a pilot where two real coding agents edited one shared file, they made additive edits that git merged cleanly, so the uncoordinated baseline already scored 1.00; agents also kept to planner-assigned scopes (leakage 0.00, K = 5).
- against: [[agent-pr-conflicts-mostly-source]] In a merge replay of agent pull requests, 84.4% of 1,646 conflicted files were source; without two pairs that held 1,140 of those files, source was 66% of 506.
- for: [[agent-pr-conflicts-often-outside-source]] Two pairs held 1,140 of 1,646 conflicted files in a study of agent pull requests; by pair, 34% of conflicting pairs touched no source file, only manifests, lockfiles, changelogs, READMEs, CI config and agent instruction files.
- for: [[agent-prs-overlap-and-conflict]] Of 33,596 agent pull requests, 79.4% were open while another in the same repository was; replayed pairs conflicted textually 19.8% of the time for one agent (119/601) and 41.7% across agents (48/115).
- for: [[conflict-rate-grows-with-concurrency]] Two concurrent changes in one area had a 5% real-conflict rate and sixteen had 40%; changes only one to ten hours stale still broke main 10 to 20% of the time.
- technique: [[aggregates-rebuilt-from-main]] Nobody merges generated aggregate files by hand: one actor recomputes them from main on every push, so contributors never edit them.
- technique: [[cascade-merge-cheapest-first]] Run git's line merge first and keep a clean result that parses with no duplicate keys; else solve only conflict hunks, then a full tree merge, with a 10 s cap falling back to git.
- technique: [[change-coupling-from-log]] From the git log alone, each file pair in a commit gains a shared revision; coupling is shared over mean revisions of both files, x 100. Check against it a hand-kept list of files parallel work must not share.
- cited by nana-pi/requirements-trace-rail: met: docs/code-map.md and the requirements tree are optional ignored local files; --check renders them in memory and never reads a local copy.
- cited by nana-pi/lane-worktree-isolation: partial: The seat guide serializes lanes sharing AGENTS.md, REQUIREMENTS.md, the seat guide, the shared working section or code-map.config.json, but only as text the seat follows.
- cited by second-brain/parallel-lanes: partial: INDEX and hub lists are regenerated after merge, store text is union-merged and exact duplicate lines dropped; cross-lane duplicate ideas and evidence are left to a merge-repair agent.

### agent-as-tool-or-handoff-by-turn-owner
Statement: Call a specialist agent as a tool when it does a bounded subtask and the caller should keep the conversation; hand off when routing is the workflow and the specialist should own the rest of the turn.
Kind: tradeoff; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 2

### agent-per-working-copy
Statement: Give each agent working in parallel a small subtask in its own working copy and branch, untracked files included, so each result can be reviewed and merged on its own. Copy-on-write clones keep such copies cheap.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps parallel-tasks-collide-in-shared-files; supports fan-out-only-for-separable-work
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 7
- for: [[cow-worktree-disk-cost]] On one macOS repository of 153,607 files, a copy-on-write worktree with untracked files took 75 MiB, against 479 MiB for a plain git worktree without them and 27 GiB with them copied.
- technique: [[worktree-agent-told-to-stay-in-copy]] Tell an agent in its own worktree to work only there, even if other instructions name the main checkout, since an inherited or task prompt naming the project path walks it back. A directive, not a sandbox.
- cited by nana-pi/lane-worktree-isolation: met: Launch refuses unless cwd is the root of a linked worktree on branch feat/<lane>, and re-validates root, git dir and branch before each attempt.
- cited by second-brain/parallel-lanes: met: Each batch and the fix lane run in their own git worktree and branch, merged on their own.

### budget-risk-factors-per-task
Statement: Count the risk factors a task carries, such as agent-written code, handoffs and hard features, and cap how many one task combines. Give risky work a single end-to-end owner.
Kind: principle; parent: None; also hubs: []
Relations: supports small-diffs-for-review
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### busy-agent-input-steered-or-queued
Statement: Input sent to an agent while it works is either steered into the running turn at a safe point or queued for after the turn, and never dropped, even when a steer fails.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts deliver-messages-when-agent-idle
Evidence: 0 findings for, 0 against, 0 mixed, 6 techniques; Implementations lines: 7
- technique: [[abort-then-inject-for-send-now]] Where a steer lands only after the running tool finishes, make send-now abort the run first, poll for idle up to 10000 ms, recheck that the message was not cancelled meanwhile, then inject it.
- technique: [[classify-steering-as-plan-diff]] Wrap a user's mid-task hint in an instruction to classify it as add, modify or cancel task, or extra context, and change only the affected plan tasks; a small fast model acknowledges the hint at once.
- technique: [[correction-rewrites-queued-message]] When a user edits or deletes a message, send the correction to every agent the original reached; where the unread original still waits in an agent's queue, rewrite or remove it there, so no turn is spent on the correction.

### cap-parallel-agents-at-the-constraint
Statement: Limiting agent lanes in flight can help through queueing at shared constraints, such as a reviewer, CI runners or CPU; set the cap from the scarcest one, not free slots (inferred from a human-team case).
Kind: tradeoff; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps parallel-tasks-collide-in-shared-files; borrows_from judge-part-changes-by-whole-run
Evidence: 2 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 5
- for: [[lower-wip-shorter-lead-time-one-team]] In one nine-person team, lower WIP, pull and small batches went with mean lead time falling from 22.8 to 14.4 working days, development time from 9.2 to 2.5 days, and releases rising from 2 to 16 a month.
- for: [[reservations-slowed-at-sixty-agents]] A shared file-reservation service missed its 5 s p99 budget in a 60-agent swarm, at about 15 s p99.
- technique: [[admit-by-model-on-shared-router]] Per local model endpoint, cap requests in flight and distinct models in flight, so sessions on different models of a router that keeps few models loaded take turns instead of forcing a model load at every step.
- technique: [[count-live-children-for-slots]] Enforce the cap where work launches, counting live work, not status records, in the unit the constraint sees, such as an open worktree whose branch is unmerged (inferred). Counting live child processes suits only one-process jobs.
- technique: [[stagger-launch-behind-leader]] Start the first agent alone; release the others when it produces real model activity, prose or a tool call, or when a stagger delay elapses. A separate cap limits how many run at once.
- cited by nana-pi/lane-worktree-isolation: partial: The roster's lanes line caps building lanes per machine (plus two in planning), and test-locked serializes full suites, but the cap is a set number held by seat text, not derived from the scarcest constraint.
- cited by second-brain/parallel-lanes: gap: Four lanes is a constant, not set from the scarce resource (verifier time, merge repair, token budget).

### concurrent-agents-conflict-through-reads
Statement: Agents acting at once on one live shared system can each succeed yet leave a state no serial order would produce, because one acted on what it read before another's write. Disjoint write sets and fork-and-merge catch only textual conflicts.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps parallel-tasks-collide-in-shared-files; overlaps single-writer-agents
Evidence: 2 findings for, 0 against, 0 mixed, 10 techniques; Implementations lines: 5
- for: [[ordered-notices-near-serial-correctness]] On ten hand-built contended pairs, uncoordinated agents passed 13%. MTPO came within 5% of serial correctness, 1.4x faster, about 1.15x serial tokens; 2PL had 0.81 deadlocks per trial, OCC 0.95 aborts and 1.83x tokens.
- for: [[rename-aside-reclaim-double-winners]] With 32 processes over 25 races, reclaiming a stale lock by renaming it aside gave more than one winner in 12 races; a re-check under a second lock gave 0. The rename claims a path, not the state judged stale.
- technique: [[batch-only-read-only-tool-calls]] Batch consecutive calls to tools that are read-only and not exclusive to run at once; run every other call alone, in its original order.
- technique: [[cas-apply-on-frozen-snapshot]] Decide an agent run's next state with a pure function over a frozen snapshot; the executor applies one typed action under compare-and-swap, and a failed swap re-enqueues a fresh pass rather than retrying with stale data.
- technique: [[notify-reader-instead-of-lock]] When a write touches an object another agent already read, append one message to that agent's context naming the object and its new value; the agent judges whether a premise broke and patches only the affected steps.

### coordinate-for-agent-death
Statement: When agents coordinate, any of them can vanish mid-task through context overflow, a crash or a reset. Hold claims as leases that expire and can be reclaimed, and give no single agent a role whose loss stops the rest.
Kind: principle; parent: None; also hubs: []
Relations: supports parallel-tasks-collide-in-shared-files
Evidence: 1 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- for: [[dead-peer-waits-and-false-sends]] Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Over 8 pairs, 31% of all messages were lost (16 sent, 11 delivered), each send returning success.
- technique: [[file-reservation-leases]] Coordinate agents in one checkout with file reservations held as leases: a glob, a holder and an expiry, checked with a symmetric overlap test, so a crashed agent cannot hold a lock forever.
- technique: [[peer-liveness-by-expiring-key]] Each agent refreshes an alive key with a 600s TTL every step; a lapsed key means the peer is gone, so a killed agent is detected without its cooperation and told apart from one that exited or has not started.

### deliver-messages-when-agent-idle
Statement: When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle, so agents do not interrupt each other mid-task.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts busy-agent-input-steered-or-queued; overlaps single-writer-agents
Evidence: 0 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 8
- technique: [[ack-required-thread-messages]] Deliver agent-to-agent findings as thread messages with a subject, body, thread id and an ack-required flag; an inbox cursor advances only after a page is handled.
- technique: [[blocking-inbox-tool]] For an agent CLI whose loop cannot be injected into, offer inbox delivery as a tool that blocks server-side until a message arrives (100 to 30000 ms), so waiting on a peer is an idle call, not a busy loop.
- technique: [[inbox-envelope-with-sender-id]] At each turn, inject queued messages from users, agents, systems and webhooks into the prompt in one shape: a JSON envelope with a typed sender id between fixed begin and end markers.

### discount-restated-contributions
Statement: Where many agents earn a shared reward for contributions, a contribution that restates the work it builds on must earn less, or agents are paid for repeating each other.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- technique: [[discount-echo-contributions]] Flag a new contribution whose word-level Jaccard similarity to its parent is at least 0.8 as an echo and multiply its reward by 0.3; block exact duplicates among siblings by content hash.

### fan-out-only-for-separable-work
Statement: A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection, independent checking, or measured tool confusion. On small bounded tasks fan-out raises cost and lowers success.
Kind: tradeoff; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps single-writer-agents; supports cost-beside-accuracy
Evidence: 25 findings for, 4 against, 1 mixed, 16 techniques; Implementations lines: 53
- against: [[cheap-worker-orchestrator-scored-lower]] On work larger than any context window, an orchestrator with cheap workers cost about half the frontier model solo, for a lower score; on routine search it paid as tail insurance but reversed on the harder full set.
- against: [[filtered-view-missed-relevant-lines]] A small-model file viewer that returns only query-relevant line ranges had recall 0.94, missing about 6% of relevant lines, which can include the lines holding a bug.
- against: [[scout-handoff-effect-not-significant]] In a paired calibration over 99 tasks, a cheap scout's handoff raised fixers' solve rate by a pooled +1.8 pp (CI −1.0 to +4.5, p=0.40); no handoff contrast was significant, and for one fixer it hurt by 4 pp.
- against: [[weak-planner-zeroed-plan-execute]] On 60 MCP-Atlas tasks, Qwen-4B scored 33.3 alone and 0.0 as planner and executor of a plan-execute team; with a 27B executor the team scored 69.1.
- mixed: [[two-proposers-no-better-than-one]] At 20 proposals on circle packing, two proposer workers of 10 each did not beat one worker of 20: radius sums 2.3729279721 against 2.4480910215, with 9 and 8 of 20 proposals timing out.
- for: [[batch-judges-by-file-cut-agents]] One judge agent per finding made the judge bill grow with recall; batching judges by source file cut 32 agents to 7 with identical discrimination.
- for: [[concurrent-run-failure-classes]] Coding 1,062 concurrent sub-agent trajectories against matched sequential runs found 804 failure instances; the largest classes were fan-out budget exhaustion (154), early sub-agent termination (128), deliverable overwrite (120) and artifact leakage (54).
- for: [[delegation-lowered-medal-rate]] Delegation to a subagent dropped medal rate from 55.7% to 45.2%, and broadcast plus three parallel workers reached 33.3%; no added orchestration beat the single-session base.
- technique: [[bounded-read-only-search-subagent]] Give a retrieval subagent a fixed small budget, up to 8 parallel tool calls per turn and at most 4 turns (3 explore, 1 answer), and only read-only tools: grep, glob and read.
- technique: [[digesters-keep-raw-traces-from-analyst]] Read-only digester subagents each inspect one trajectory and return structured conclusions; the analyst never reads raw traces and aggregates the digests into failure modes, capability gaps and success habits.
- technique: [[dispatch-hook-adds-symbol-context]] A pre-tool hook on sub-agent dispatch picks code-analysis layers by intent patterns, fetches context for up to 3 symbols named in the prompt, and rewrites the sub-agent's prompt with it.
- cited by second-brain/two-stage-extraction: met: Extractors split only the separable part, reading notes in chunks of 8; they write no store state, and one resolver per lane decides.

### shared-roster-lets-agents-pick-roles
Statement: Parallel agents can specialize without anyone assigning roles: each keeps its own role file, rewritten only when its work really shifts, and every agent reads a consolidated roster of all roles before planning.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps shared-work-view-carries-coordination; contrasts same-model-swarms-fail-together
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### shared-work-view-carries-coordination
Statement: When several agents write parts of one change, letting each see the others' actual work, such as a shared scratchpad, task list or git remote, can carry the coordination; messages alone do not, and can leave two agents below one.
Kind: principle; parent: None; also hubs: []
Relations: overlaps single-writer-agents; overlaps share-full-traces-between-agents; overlaps shared-roster-lets-agents-pick-roles
Evidence: 3 findings for, 1 against, 0 mixed, 3 techniques; Implementations lines: 4
- against: [[prior-edit-history-doubled-overwrites]] When a follow-up agent serving a different request was shown the earlier agent's edit history, overwrites of that work rose from 15% to 30%, and agents used git revert on it.
- for: [[blocking-questions-held-unanswered]] Over 62 timed-out blocking questions, the peer held the message in 58 yet took a median 7 more actions without replying; a longer timeout would rescue 4/61 at 120s.
- for: [[coordination-ablation-sharing-carries-value]] In a one-feature-off ablation over 50 pairs, removing the shared scratchpad cost 16 passes and the task list 11; messaging-only cooperation scored 26%, below coop with git (56%) and team (62%).
- for: [[uniform-frontier-cut-contribution-inequality]] In a live multi-agent knowledge tree, making frontier visibility uniform cut the Gini of node impact from 0.503 to 0.070 and depth-1 concentration from 82% to 21.3%; impact stayed power-law-like.
- technique: [[lead-prompt-integration-hard-rule]] Open a team lead's prompt with a hard rule that integrating members' patches is its job, have it write a plan dividing file regions per feature, and allow submission only after a five-item checklist.
- technique: [[mix-cold-items-into-shared-frontier]] Fill the frontier shown to agents with 70% hot items by impact and 30% cold but alive items (continued 1-2 times, under two weeks old), shuffled so list order does not read as a recommendation.
- technique: [[shared-view-ranking-steers-contribution]] They extend what it shows them, so a view ranked by impact can concentrate their work on a few items.
