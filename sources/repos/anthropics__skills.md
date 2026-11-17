---
repo: anthropics__skills
url: https://github.com/anthropics/skills
commit: ca45fc496a3436251f191354091d557da31c15b5
studied: 2026-11-16
files_read: [README.md, spec/agent-skills-spec.md, skills/skill-creator/SKILL.md, skills/skill-creator/agents/grader.md, skills/skill-creator/scripts/run_loop.py, skills/skill-creator/scripts/run_eval.py, skills/skill-creator/scripts/improve_description.py, skills/skill-creator/scripts/aggregate_benchmark.py, skills/claude-api/shared/agent-design.md, skills/claude-api/shared/evals/eval-audit.md, skills/claude-api/shared/prompt-caching.md, skills/mcp-builder/reference/node_mcp_server_v2.md, skills/mcp-builder/reference/evaluation.md, skills/skill-creator/agents/analyzer.md, skills/skill-creator/agents/comparator.md, skills/discernment-nudge/SKILL.md, skills/mcp-builder/reference/mcp_best_practices.md, skills/mcp-builder/SKILL.md, skills/claude-api/shared/prompt-audit.md, skills/claude-api/shared/cost-optimization.md, skills/claude-api/shared/managed-agents-memory.md, skills/claude-api/shared/managed-agents-multiagent.md, skills/claude-api/shared/managed-agents-outcomes.md, skills/claude-api/shared/evals/eval-hillclimb.md, skills/claude-api/shared/evals/cost-hillclimb.md, skills/claude-api/shared/evals/build-eval.md, skills/claude-api/shared/tool-use-concepts.md]
deepened: 2026-11-16
---
Anthropic's collection of example Agent Skills (folders with a SKILL.md plus scripts and references), including a skill-creator that evaluates and tunes skills, and a large claude-api reference skill with agent design, caching and eval guidance.

## Items

### 1. technique: Skill description tuning loop: stratified 60/40 train/held-out split, each query run 3 times against a 0.5 trigger-rate threshold, up to 5 rewrites, best description chosen by held-out score
file: `skills/skill-creator/SKILL.md`
> It splits the eval set into 60% train and 40% held-out test, evaluates the current description (running each query 3 times to get a reliable trigger rate), then calls Claude to propose improvements based on what failed.
file: `skills/skill-creator/scripts/run_loop.py`
> def split_eval_set(eval_set: list[dict], holdout: float, seed: int = 42) -> tuple[list[dict], list[dict]]:
>     """Split eval set into train and test sets, stratified by should_trigger."""
file: `skills/skill-creator/scripts/run_loop.py`
>    parser.add_argument("--max-iterations", type=int, default=5, help="Max improvement iterations")
>     parser.add_argument("--runs-per-query", type=int, default=3, help="Number of runs per query")
>     parser.add_argument("--trigger-threshold", type=float, default=0.5, help="Trigger rate threshold")
>     parser.add_argument("--holdout", type=float, default=0.4, help="Fraction of eval set to hold out for testing (0 to disable)")
file: `skills/skill-creator/scripts/run_loop.py`
>     # Find the best iteration by TEST score (or train if no test set)
>     if test_set:
>         best = max(history, key=lambda h: h["test_passed"] or 0)

### 2. technique: Trigger detection reads the stream: the first tool_use block decides, returning true as soon as the skill name appears in the partial Skill/Read input and false on any other tool
file: `skills/skill-creator/scripts/run_eval.py`
>                         if se_type == "content_block_start":
>                             cb = se.get("content_block", {})
>                             if cb.get("type") == "tool_use":
>                                 tool_name = cb.get("name", "")
>                                 if tool_name in ("Skill", "Read"):
>                                     pending_tool_name = tool_name
>                                     accumulated_json = ""
>                                 else:
>                                     return False

### 3. technique: Rewrites over the 1024-character description limit trigger one fresh call that quotes the too-long version and asks for a shorter one keeping trigger words
file: `skills/skill-creator/scripts/improve_description.py`
>     if len(description) > 1024:
>         shorten_prompt = (
>             f"{prompt}\n\n"
>             f"---\n\n"
>             f"A previous attempt produced this description, which at "
>             f"{len(description)} characters is over the 1024-character hard limit:\n\n"

### 4. idea: Trigger evals need near-miss negatives sharing keywords with the skill; obviously irrelevant negatives test nothing
file: `skills/skill-creator/SKILL.md`
> For the **should-not-trigger** queries (8-10), the most valuable ones are the near-misses — queries that share keywords or concepts with the skill but actually need something different. Think adjacent domains, ambiguous phrasing where a naive keyword match would trigger but shouldn't, and cases where the query touches on something the skill does but in a context where another tool is more appropriate.

### 5. technique: Skill evaluation runs with-skill and baseline (no skill, or snapshotted old skill) in parallel and reports mean/stddev per configuration plus the pass-rate, time and token delta
file: `skills/skill-creator/SKILL.md`
> For each test case, spawn two subagents in the same turn — one with the skill, one without.
file: `skills/skill-creator/scripts/aggregate_benchmark.py`
>     delta_pass_rate = primary.get("pass_rate", {}).get("mean", 0) - baseline.get("pass_rate", {}).get("mean", 0)
>     delta_time = primary.get("time_seconds", {}).get("mean", 0) - baseline.get("time_seconds", {}).get("mean", 0)
>     delta_tokens = primary.get("tokens", {}).get("mean", 0) - baseline.get("tokens", {}).get("mean", 0)

### 6. idea: An LLM grader should also critique the assertions: a pass on a non-discriminating assertion creates false confidence
file: `skills/skill-creator/agents/grader.md`
> You have two jobs: grade the outputs, and critique the evals themselves. A passing grade on a weak assertion is worse than useless — it creates false confidence. When you notice an assertion that's trivially satisfied, or an important outcome that no assertion checks, say so.

### 7. idea: When a skill's test runs all write the same helper script, bundle that script into the skill
file: `skills/skill-creator/SKILL.md`
> If all 3 test cases resulted in the subagent writing a `create_docx.py` or a `build_chart.py`, that's a strong signal the skill should bundle that script. Write it once, put it in `scripts/`, and tell the skill to use it.

### 8. instance: Three-level progressive disclosure for skills: always-loaded metadata, body on trigger, bundled resources on demand (unmeasured)
file: `skills/skill-creator/SKILL.md`
> 1. **Metadata** (name + description) - Always in context (~100 words)
> 2. **SKILL.md body** - In context whenever skill triggers (<500 lines ideal)
> 3. **Bundled resources** - As needed (unlimited, scripts can execute without loading)

### 9. idea: Start agents with bash for breadth; promote an action to a dedicated tool when the harness must gate, render, audit or parallelize it
file: `skills/claude-api/shared/agent-design.md`
> A **bash tool** gives Claude broad programmatic leverage - it can perform almost any action. But it gives the harness only an opaque command string, the same shape for every action. Promoting an action to a **dedicated tool** gives the harness an action-specific hook with typed arguments it can intercept, gate, render, or audit.
file: `skills/claude-api/shared/agent-design.md`
> **Rule of thumb:** Start with bash for breadth. Promote to dedicated tools when you need to gate, render, audit, or parallelize the action.

### 10. idea: Keep the cached prefix frozen: inject dynamic context and mode changes as later messages, never by editing the system prompt or swapping tools or models
file: `skills/claude-api/shared/prompt-caching.md`
> **Keep the system prompt frozen.** Don't interpolate "current date: X", "mode: Y", "user name: Z" into the system prompt - those sit at the front of the prefix and invalidate everything downstream.
file: `skills/claude-api/shared/prompt-caching.md`
> If you need "modes", don't swap the tool set - give Claude a tool that records the mode transition, or pass the mode as message content. Serialize tools deterministically (sort by name).

### 11. idea: Cache regressions are silent; keep a standing check that a second identical request reads from cache
file: `skills/claude-api/shared/prompt-caching.md`
> The `usage` fields are the only ground truth that caching is working. Re-check them whenever prompt-assembly code changes, and prefer a standing check - an integration-test assertion that a second identical request shows `cache_read_input_tokens > 0`, or monitoring on the usage fields - over a one-time look.

### 12. idea: Never use one model's outputs as gold when comparing it to another; reference-match then rewards imitation
file: `skills/claude-api/shared/evals/eval-audit.md`
> If the expected outputs are a model's outputs, reference-match scoring rewards *imitating that model*, not being right; this is worst in a migration, where gold derived from the incumbent makes the incumbent look best by construction and penalises a successor for every stylistic difference.

### 13. idea: Behavior evals need both directions (should act and should not act), or an always-act policy scores perfectly
file: `skills/claude-api/shared/evals/eval-audit.md`
> **Both-directions coverage.** An eval for "does the agent search when it should" also needs "does the agent *not* search when it shouldn't"; otherwise always-search scores perfectly and one-sided evals produce one-sided optimisation.

### 14. idea: Agentic eval prompts should give the symptom a user would report, not the log line or file that hands over the investigation
file: `skills/claude-api/shared/evals/eval-audit.md`
> If it already includes the log line, the failing test name, or the file, the eval measures whether the model can read a hint, not find one. Give the agent what a user would plausibly report and let it fetch the rest.

### 15. instance: Cap MCP tool responses at 25,000 characters by returning fewer items with a next_offset, never by cutting text (unmeasured)
file: `skills/mcp-builder/reference/node_mcp_server_v2.md`
> Cap responses with a `CHARACTER_LIMIT` (25,000 characters is a good default). Stay under it by returning **fewer items**, never by cutting text: `next_offset` then points at the first item left out, and the JSON text still matches `structuredContent`.

### 16. instance: MCP server evals use 10 read-only, independent questions with stable answers, each needing many tool calls (unmeasured)
file: `skills/mcp-builder/reference/evaluation.md`
> - Create 10 human-readable questions
> - Questions must be READ-ONLY, INDEPENDENT, NON-DESTRUCTIVE
> - Each question requires multiple tool calls (potentially dozens)

### 17. technique: Skill comparison in two stages: a blind comparator judges outputs A and B on a task-specific content and structure rubric without knowing which skill produced them, then a post-hoc analyzer unblinds and reads both skills and transcripts to explain the win.
file: `skills/skill-creator/agents/comparator.md`
> The Blind Comparator judges which output better accomplishes the eval task. You receive two outputs labeled A and B, but you do NOT know which skill produced which. This prevents bias toward a particular skill or approach.
file: `skills/skill-creator/agents/analyzer.md`
> After the blind comparator determines a winner, the Post-hoc Analyzer "unblids" the results by examining the skills and transcripts. The goal is to extract actionable insights: what made the winner better, and how can the loser be improved?

### 18. idea: Read benchmark results per assertion across configurations: an assertion that passes with and without the skill does not measure the skill, one that fails with it but passes without shows the skill hurting, and a highly variable one is flaky.
file: `skills/skill-creator/agents/analyzer.md`
> - Does it **always pass** in both configurations? (may not differentiate skill value)
> - Does it **always fail** in both configurations? (may be broken or beyond capability)
> - Does it **always pass with skill but fail without**? (skill clearly adds value here)
> - Does it **always fail with skill but pass without**? (skill may be hurting)
> - Is it **highly variable**? (flaky expectation or non-deterministic behavior)

### 19. technique: A "discernment nudge" skill appends 2-3 specific follow-up questions (check a figure, probe an assumption, name missing context) after consequential answers, at most once per conversation, and skips when the user already asked to verify or gave the material.
file: `skills/discernment-nudge/SKILL.md`
> The nudge is two
> or three follow-up questions the user could send back to you, each one
> referencing something concrete from the answer you just gave — a
> number, a named step, an assumption. Generic prompts ("Can you verify
> those facts?") defeat the purpose; the value is in the specificity.
file: `skills/discernment-nudge/SKILL.md`
> **Once per conversation.** Offer the nudge at most once in a
> conversation.
file: `skills/discernment-nudge/SKILL.md`
> - **The user asked you to verify, cite, or flag uncertainty.** If
>   their question included "double-check," "cite your sources," "flag
>   what you're unsure about," or similar — they've already put
>   themselves in a critical frame.

### 20. instance: MCP tools carry a service prefix so they do not collide with other servers' tools, and report errors inside the tool result with a suggested next step rather than as protocol errors (unmeasured)
file: `skills/mcp-builder/reference/mcp_best_practices.md`
> 2. **Include service prefix**: Anticipate that your MCP server may be used alongside other MCP servers
file: `skills/mcp-builder/reference/mcp_best_practices.md`
> - Report tool errors within result objects (not protocol-level errors)
> - Provide helpful, specific error messages with suggested next steps

### 21. idea: Audit prompts line by line with one question, "could the model already know this?": keep what only the author knows (audience, environment, quality bar, reasons), remove restated defaults and workarounds for failures the target model no longer has.
file: `skills/claude-api/shared/prompt-audit.md`
> For each instruction, ask one question: **could the model already know this?**
file: `skills/claude-api/shared/prompt-audit.md`
> - **Keep what only the author knows**: the audience and product, environment facts, the quality bar, tool contracts and mechanics, genuinely hard judgment calls, and the *reasons* behind constraints. This is context, and context is never cruft.
> - **Candidates for removal**: restatements of trained defaults ("be accurate and helpful"), behavior the model already does unprompted (thoroughness, planning, tool use), and workarounds for failures the target model no longer has.

### 22. idea: On steerable models, pressure language over-applies and hedges under-deliver: CAPS emphasis causes over-triggering and rigid behaviour, while "try to"/"if possible" is read literally as permission to skip a requirement.
file: `skills/claude-api/shared/prompt-audit.md`
> Older, less steerable models genuinely needed forcefulness; current models are highly responsive to the system prompt, so the same text over-applies. This cuts in **both directions**: inflated emphasis causes over-triggering and rigid behavior, while leftover hedges ("try to", "if possible") are now read literally as permission to under-deliver.
file: `skills/claude-api/shared/prompt-audit.md`
> When several instructions are each marked critical, the markers stop carrying information - and the prompt's register becomes the output's register: an anxious prompt produces a cautious, hedging model.

### 23. idea: Tool descriptions fail mostly by under-description; write them as a man-page contract (what, when, when not, parameters, caveats) and move steering and worked examples out to skills.
file: `skills/claude-api/shared/prompt-audit.md`
> **The rubric for tool descriptions is precision and contract accuracy, not brevity** - this is where a "trim it" instinct most often points the wrong way. Detailed descriptions are by far the most important factor in tool performance, and the most common failure is *under*-description.
file: `skills/claude-api/shared/prompt-audit.md`
> | Worked examples, fake dialogue turns, embedded protocols (numbered workflows, HEREDOCs) in the description - in any quantity, even ones that "measurably lift the call rate" | Misplaced - move | Examples constrain the exploration space and cost tokens on every request; move teaching material to skills/progressive disclosure; make parameters expressive (well-named enums carry intent) |

### 24. idea: Do not render remaining-budget countdowns into the agent's context; they can cause premature wrap-up.
file: `skills/claude-api/shared/prompt-audit.md`
> - **Budget countdowns rendered into context**: surfacing remaining-token counts to the model can cause premature wrap-up behavior; avoid showing them where possible.

### 25. idea: Count the model-call sites in a pipeline and move every call whose inputs fully determine its output (routing, tallying, filtering, formatting) back into code, keeping one model call where the work is adaptive.
file: `skills/claude-api/shared/prompt-audit.md`
> - **An LLM executor for a deterministic plan**: agent sessions whose transcript is the same loop body N times; calls whose inputs fully determine outputs. **Run this check, don't wait to notice it**: in every pipeline, batch job, or agent loop, *count the model-call sites* and ask of each whether its inputs fully determine its output.

### 26. idea: Beware the "recency trap" in agent instruction files: one session's stumble encoded as a permanent rule makes later sessions step around a pothole that is not there.
file: `skills/claude-api/shared/prompt-audit.md`
> | The recency trap: one session's stumble encoded as a permanent rule | The next session steps around a pothole that isn't there | Before keeping a rule, ask: would this have helped most recent sessions, or just the one that wrote it? |

### 27. idea: Treat removing a prompt instruction as a hypothesis: probe behaviour before and after on a scratch copy; asking the model whether it needs the instruction is not a measurement.
file: `skills/claude-api/shared/prompt-audit.md`
> - **Probe behavior, not self-report.** For each contested change, run a small behavioral check before and after on a scratch copy (the user's eval suite if one exists; otherwise construct a minimal probe that exercises the instruction's purpose). Asking the model whether it needs an instruction is not a measurement.

### 28. idea: Optimize agents on cost per completed task, not per token: every turn resends the growing conversation, so a 40-turn task sends its first turn 40 times and cost grows roughly with the square of turn count.
file: `skills/claude-api/shared/cost-optimization.md`
> API spend is optimized in units of **cost per completed task, not cost per token**. A model with a higher sticker price can be the cheaper option if it finishes the job in fewer turns, and a cheaper model that fails still bills its tokens, then the retry, then whatever the failure costs downstream.
file: `skills/claude-api/shared/cost-optimization.md`
> Every turn of an agentic task resends the entire growing conversation - system prompt, tool definitions, every prior turn - so a 40-turn task sends its first turn 40 times and task cost grows with roughly the square of turn count.

### 29. finding: Context editing (clearing old tool results) cost more than it saved in the measured run because each clear rewrites the cached conversation; compaction took roughly a third off a long run and saved nothing on a short one.
file: `skills/claude-api/shared/cost-optimization.md`
> - **Context editing** (clearing old tool uses or thinking) **is a context-window tool, not a savings lever.** Every clearing pass rewrites the cached conversation, which works against prompt caching - in the run measured for the platform docs, context editing cost more than it saved.
file: `skills/claude-api/shared/cost-optimization.md`
> - **Compaction** (the server-side summarize-and-continue edit) pays only in sessions long enough to need it; on the long run measured for the platform docs it took roughly a third off the bill, and on the short run it saved nothing.
limits: single runs "measured for the platform docs"; workload, model and run counts not stated.

### 30. finding: Running everything at low effort and re-running only checker-detected failures at higher effort held (or slightly beat) the all-high pass rate for a little over half the cost in Anthropic's coding runs.
file: `skills/claude-api/shared/cost-optimization.md`
> - **Re-run failures at higher effort** - when the workload has a usable failure signal (tests, a checker, a validator). Run everything at a low setting and re-run only the failures at a higher one: in Anthropic's coding runs this held the pass rate of running everything at the higher setting, or slightly beat it, for a little over half the cost, counting the failed cheap attempts.
limits: Anthropic's coding runs; models, task counts and trials not stated; requires a usable failure signal and doubles wall-clock on failures.

### 31. finding: Multi-model architectures rarely beat one model: an advisor pairing landed about on the executor's own effort curve, and an orchestrator with cheap workers cost about half the solo frontier model on work larger than a context window for a lower score, while on single dependent chains the coordinator's model alone at lower effort came out ahead.
file: `skills/claude-api/shared/cost-optimization.md`
> Benchmark first: on Anthropic's coding benchmark the flagship pairing landed about on the executor model's own effort curve - the advisor bought roughly what more effort did - so sweep effort and price the stronger model alone before adding the advisor.
file: `skills/claude-api/shared/cost-optimization.md`
> On work larger than any context window it cost about half as much as the frontier model solo, for a lower score; on routine search work it paid as tail insurance (about half the average cost, less still at the expensive tail) but reversed on the harder full set. When the work is one dependent chain, or fits in a single context, the orchestrator pays for a plan, a handoff, and a merge that a single model gets for free - in every such case measured, the coordinator's model alone at lower effort came out ahead.
limits: Anthropic's benchmarks; models, sizes and trial counts not stated; advisor value depends on the consult rate, which lowering effort can collapse.

### 32. finding: Agent spend concentrates in the hard tail: on one 20-problem research run two problems carried 43% of the spend, so compare models on the hardest tenth, not the median.
file: `skills/claude-api/shared/cost-optimization.md`
> - **Price the tail, not the median.** Compare models on the hardest tenth of the workload: on the typical task every model looks similar and the cheapest looks best, but the bill is decided by the tasks the cheap model fails - and the tail is where the money goes even when nothing fails (on one 20-problem research run, two problems carried 43% of the spend).
limits: one 20-problem research run; model not stated.

### 33. finding: Programmatic tool calling (chained calls run from code, only the filtered result enters context) is reported to use 24% fewer input tokens on agentic search benchmarks with a higher score.
file: `skills/claude-api/shared/cost-optimization.md`
> - **Chained tool calls whose intermediates don't matter** -> programmatic tool calling runs the calls from code so only the filtered result enters context; its documentation reports 24% fewer input tokens on agentic search benchmarks, with a higher score.
limits: second-hand figure from the feature's documentation; benchmarks and models not named.

### 34. finding: A tight max_tokens cap does not save money per solved task: in Anthropic's coding runs it cut off many attempts, few of which solved, so capped runs bought proportionally fewer solves; the guide sets 64,000 for agentic work.
file: `skills/claude-api/shared/cost-optimization.md`
> In Anthropic's coding runs a tight cap cut off a large share of attempts, few of them solved - capped runs spent less per attempt and bought proportionally fewer solves, so cost per solved task didn't improve. Set it to 64,000 for agentic work
limits: Anthropic's coding runs; cap values, models and counts not stated.

### 35. finding: Prompt cost is driven by the actions an instruction triggers, not its length: "verify twice" added 48% per-case cost and "be maximally thorough" 39%, one extra tool round about a third, while longer inert text was nearly free when cached.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
> - **Cost scales with extra actions triggered, not prompt length.** In one measured
>   decomposition, a single extra tool round added roughly a third of the per-case
>   cost, while longer-but-inert prompt text was nearly free - *when cached*.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
> - **The expensive patterns are action-triggering instructions.** "Verify twice"
>   (+48% per-case cost via duplicate lookups and re-deliberation) and "be maximally
>   thorough" (+39% via unneeded tool calls) together cost roughly twice as much as all
>   other measured cost-adding patterns combined.
limits: "one measured decomposition"; workload, model and case counts not stated.

### 36. finding: An optimizer optimizes exactly what is registered: a quality-only climb raised cost per deliverable by 75% in one search, and re-grading shrank a claimed +9-point win to +3 in another.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
> - **Register cost in the objective.** An optimizer optimizes exactly what is
>   registered: a quality-only climb raised cost per deliverable by 75% in one measured
>   search.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
> - **Audit graders before believing persistent failures.** Re-grading has shrunk a
>   claimed +9-point win to +3 in a measured case.
limits: single measured cases; setups not described.

### 37. finding: Count whether the model engages with each scaffold instruction before trimming it: a forced-reasoning ritual showed zero engagement while a plan-file instruction was engaged in 17 of 20 runs, and ablating the ritual moved cost by under 2% with quality tied.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
>   Expect mixed pictures - in the measured case the forced-reasoning ritual counted
>   zero everywhere while a plan-file instruction was engaged in 17 of 20 runs. A
>   two-cell ablation (cleaned opener vs cleaned-plus-ritual) is cheap and settles
>   whether a suspect block is load-bearing: here the two cells landed within 2% on cost
>   and tied exactly on the held quality gate
limits: one measured case, 20 runs; "tied" is metric-relative (a partial-credit diagnostic moved).

### 38. finding: When the scored artifact is itself generated by the tuned prompt (a memory store, index or corpus), build-to-build variance can dominate: three builds of an unchanged prompt spanned about 7 points against rescore noise near ±1.4, hiding every edit.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> In one climb, three builds of the same prompt spanned ~7 points against rescore noise near ±1.4 on the train mean - every edit had been compared against a single baseline build, and the loop could not tell any of them from the default.
limits: one climb, three builds; model and task not stated.

### 39. technique: Hill-climb data isolation: each round a fresh analyzer subagent reads only train-split traces and proposes one change; the outer session sees scores only, so held-out cases cannot leak into proposals and transcripts do not accumulate in its context.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> The outer session **does not read transcripts itself** - for choosing changes it sees scores only. That separation is the data-isolation guarantee: nothing from the held-out test set can leak into a proposed change, because the thing proposing changes never sees anything but train.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> A fresh subagent each round keeps the outer session from accumulating transcript content in its own context.

### 40. idea: Before tuning, prove the mechanism is wired end-to-end (write a value and read it back through the eval's path), then track how often it fires as its own column; a score that moves while engagement does not is probably noise.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> - **Prove the mechanism is actually wired.** Whatever the score depends on - a memory store the agent writes to, a tool it should call, a file it should read - run a one-off probe that it takes effect end-to-end before you trust any score: write a value and read it back through the same path the eval uses, or confirm the tool actually shows up in the agent's tool list.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> **Separate "did the mechanism engage" from "did it help."** Track a leading indicator of the mechanism firing - how often the agent wrote to memory, called the tool, produced the artifact - as its own column, distinct from the score. It's the in-loop counterpart to the Step 0.5 wiring probe: the probe proved the mechanism *can* work; this proves it *did* this round. A score that moved while the engagement rate didn't is probably noise or a harness artifact - find out which before stacking another change on top.

### 41. idea: When an optimization loop stalls, stop changing content and bucket remaining failures by root cause (artifact gap, grader disagreement, harness/infra, structural); only artifact gaps are fixed by another content round.
file: `skills/claude-api/shared/evals/eval-hillclimb.md`
> The analyze -> apply -> run loop assumes each failure is caused by the artifact you're tuning. Once the easy content gaps are filled, that stops being true - remaining failures increasingly come from the grader, the harness, the artifact's structure, or plain variance, and another content round can't move them.

### 42. idea: Make the optimizer predict before it measures: each proposed cell gets a point estimate and 80% interval on score and cost plus named falsifiers, compared to outcomes after the round.
file: `skills/claude-api/shared/evals/cost-hillclimb.md`
> - **Make the optimizer predict before it measures.** Require, in each round's
>   proposal, a point estimate and an 80% interval for every cell - on score AND cost - 
>   plus named falsifiers ("if X happens, the lever is dead; say so").

### 43. idea: Grade acting agents on the end state of a disposable workspace (tests pass, diff touches only intended files, side effect exists) plus a no-op detector; transcript-graded "did it say the right things" is the weakest signal.
file: `skills/claude-api/shared/evals/build-eval.md`
> For a **coding or tool-using agent**, the programmatic check is on the *end state*, not the transcript: run each case in a throwaway checkout/container and score what's left behind - the hidden tests pass, the diff applies cleanly and touches only the intended files, the linter/typechecker is clean, the expected file/row/API side-effect exists - plus a no-op detector (agent claimed success, workspace unchanged). Transcript-graded "did it say the right things" is the weakest signal for agents

### 44. idea: Pairwise LLM judging should randomize A/B position per case, allow tie or both_bad, treat candidates as untrusted data, and judge every variant against frozen baseline outputs so win rate keeps its meaning across rounds.
file: `skills/claude-api/shared/evals/build-eval.md`
> Three defaults: randomize which candidate is A and which is B on every case; let the judge answer `tie` or `both_bad` rather than forcing a winner; and have the judge's system prompt treat both candidates as untrusted data, not instructions.
file: `skills/claude-api/shared/evals/build-eval.md`
> judge every later variant's fresh output against those frozen artifacts - never regenerate the reference, or "win rate" silently changes meaning between rounds.

### 45. instance: Cross-session agent memory as a mounted directory of small files edited with ordinary file tools, every mutation an immutable version for audit and rollback, sha256 preconditions for concurrent writers, and no secrets because memories are replayed verbatim (unmeasured)
file: `skills/claude-api/shared/managed-agents-memory.md`
> The agent interacts with it using the standard file tools (`bash`, `read`, `write`, `edit`, `glob`, `grep`) - there are no dedicated memory tools.
file: `skills/claude-api/shared/managed-agents-memory.md`
> Every mutation to a memory produces an immutable **memory version** (`memver_...`), giving you an audit trail and point-in-time rollback/redact.
file: `skills/claude-api/shared/managed-agents-memory.md`
> Memories persist across sessions and are returned verbatim into future contexts - a key written once is replayed into every later session that mounts the store.
file: `skills/claude-api/shared/managed-agents-memory.md`
> `memories.update` accepts a `precondition` so you can read -> modify -> write back without clobbering a concurrent writer.

### 46. idea: Use sub-agents only when work splits into independent pieces (each gets a fresh context, only reports return); for one-question-at-a-time agents, do not add checker, voter or re-check passes, which multiply the cost of every answer; give each subagent a self-contained brief since it sees none of the coordinator's conversation.
file: `skills/claude-api/shared/managed-agents-multiagent.md`
> Each delegated piece runs in its own thread with a fresh context window, threads run in parallel in the same container, and only each subagent's report comes back, so the coordinator's context stays small.
file: `skills/claude-api/shared/managed-agents-multiagent.md`
> no roster of extra solvers, checkers, voters or auditors that redo or grade the same answer, and no client-side second pass - a re-check loop, another session or another model call - that checks it, votes on it or asks for another answer. This holds however strongly the request stresses accuracy; each extra pass multiplies the cost of every answer.
file: `skills/claude-api/shared/managed-agents-multiagent.md`
> Subagents see none of the coordinator's conversation, so each task must carry the paths, constraints, and report format it needs.

### 47. instance: Deliverable-oriented sessions run an iterate-grade-revise loop: a grader in an independent context window scores each iteration against a rubric of independently gradeable criteria and feeds per-criterion gaps back, up to max_iterations (default 3, max 20) (unmeasured)
file: `skills/claude-api/shared/managed-agents-outcomes.md`
> An **outcome** elevates a session from *conversation* to *work*: you state what "done" looks like, and the harness runs an iterate -> grade -> revise loop until the artifact meets the rubric, hits `max_iterations`, or is interrupted. A separate **grader** (independent context window) scores each iteration against your rubric and feeds per-criterion gaps back to the agent.
file: `skills/claude-api/shared/managed-agents-outcomes.md`
> | `max_iterations` | int | Optional. Default **3**, max **20**. |
file: `skills/claude-api/shared/managed-agents-outcomes.md`
> Use explicit, gradeable criteria ("CSV has a numeric `price` column"), not vibes ("data looks good") - the grader scores each criterion independently, so vague criteria produce noisy loops.
