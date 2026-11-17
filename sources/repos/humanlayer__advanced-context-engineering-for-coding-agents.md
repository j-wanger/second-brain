---
repo: humanlayer__advanced-context-engineering-for-coding-agents
url: https://github.com/humanlayer/advanced-context-engineering-for-coding-agents
commit: da16ab73624cd48ace04d0d0474b2957d8e7c741
studied: 2026-11-16
files_read: [ace-fca.md, wsff.md, benchmarking-new-models-on-slop-code-bench.md, benchmarking-opus-5-on-slop-code-bench.md, benchmarking-sol-fable-kimi-on-slop-code-bench.md, side-quests/where-does-the-time-go.md]
---
A docs-only repo of essays by HumanLayer's founder on using coding agents in large codebases: the "frequent intentional compaction" research/plan/implement workflow, an argument that lights-off software factories fail because RL verifiers do not reward maintainability, and three write-ups of runs on SlopCodeBench (an incrementally-revealed-requirements coding benchmark). No code; every item below is from prose.

## Items

### 1. idea: Design the whole coding workflow around context management: compact deliberately into structured artifacts (research, plan, progress) and keep context utilization around 40%-60%, starting fresh windows rather than letting a session fill.
file: `ace-fca.md`
> Essentially, this means designing your ENTIRE WORKFLOW around context management, and keeping utilization in the 40%-60% range (depends on complexity of the problem ).
file: `ace-fca.md`
> > "Write everything we did so far to progress.md, ensure to note the end goal, the approach we're taking, the steps we've done so far, and the current failure we're working on"

### 2. idea: Each agent turn is a stateless function of the context window, so optimize context for correctness, completeness, size and trajectory; the worst failures in order are incorrect information, missing information, then noise.
file: `ace-fca.md`
> That is, the contents of your context window are the ONLY lever you have to affect the quality of your output. So yeah, it's worth obsessing over.
file: `ace-fca.md`
> Put another way, the worst things that can happen to your context window, in order, are:
>
> 1. Incorrect Information
> 2. Missing Information
> 3. Too much Noise

### 3. idea: Subagents are a context-control tool, not role-play: use a fresh window to search and summarize so the parent never sees the Glob/Grep/Read noise, and make the subagent return a compaction-shaped result.
file: `ace-fca.md`
> Subagents are not about [playing house and anthropomorphizing roles](https://x.com/dexhorthy/status/1950288431122436597). Subagents are about context control.
file: `ace-fca.md`
> The most common/straightforward use case for subagents is to let you use a fresh context window to do finding/searching/summarizing that enables the parent agent to get straight to work without clouding its context window with `Glob` / `Grep` / `Read` / etc calls.

### 4. idea: Put human review where errors multiply: a bad line of research can cause thousands of bad lines of code and a bad plan line hundreds, so reviewing research and plans buys more than reviewing code.
file: `ace-fca.md`
> A bad line of code is… a bad line of code.
> But a bad line of a **plan** could lead to hundreds of bad lines of code.
> And a bad line of **research**, a misunderstanding of how the codebase works or where certain functionality is located, could land you with thousands of bad lines of code.
file: `ace-fca.md`
> When you review the research and the plans, you get more leverage than you do when you review the code.

### 5. idea: Coding RL rewards only "tests pass" (FAIL_TO_PASS, PASS_TO_PASS), so there is no penalty for eroding maintainability; more review agents raise the floor but cannot move the ceiling set by training, because maintainability has no fast oracle.
file: `wsff.md`
> How the model got to a correct answer doesn't matter. If the tests pass, we win, but there is **no penalty** for eroding codebase maintainability.
file: `wsff.md`
> Of course, more review agents and more tokens do help -- they raise the floor, catching the dumb stuff. 
> But they don't move the ceiling, because the ceiling is whatever we managed to teach the model in RL, and good design is the thing we still don't know how to teach it.

### 6. finding: On full SlopCodeBench (36 problems, 196 checkpoints per setting), ten frontier campaigns had strict pass rates of 12.24-16.33% (best GPT-6 Astra XHigh 32/196) but core pass rates of 65.8-74.0%; final checkpoints rarely pass strictly (0-3 of 36).
file: `benchmarking-new-models-on-slop-code-bench.md`
> For comparison, the benchmark also reports a "core pass rate" which is less strict, which lands in the **65.8-74.0%** pass rate for these models.
file: `benchmarking-new-models-on-slop-code-bench.md`
> Over the past few months, I ran subsets of the bench. I [started with three problems](./benchmarking-opus-5-on-slop-code-bench.md), then [tried six](./benchmarking-sol-fable-kimi-on-slop-code-bench.md). This time: **36 problems and 196 checkpoints per setting**.
file: `benchmarking-new-models-on-slop-code-bench.md`
> | GPT-6 Astra XHigh | 32/196 | 16.33% | 69.39% | $758.62 |
file: `benchmarking-new-models-on-slop-code-bench.md`
> | GLM 5.3 XHigh | 24/196 | 12.24% | 66.33% | $365.13 |
file: `benchmarking-new-models-on-slop-code-bench.md`
> | GPT-6 Astra XHigh | 3 | 1,435 | 1,178 |
limits: one run per model and effort setting; pinned v1.0 catalog, stock `just-solve` prompt, seed 42, `any-case` runner pass policy; Astra's lead over the next is two checkpoints; earlier subset runs (3 and 6 problems) are stated as not comparable; costs are recorded estimates.

### 7. finding: Higher reasoning effort did not reliably buy strict passes: XHigh vs Medium cost 4.22x for Opus 5.5 (28 -> 25 strict), 2.11x for GPT-6 SOL (30 -> 26) and 2.91x for GPT-6 Astra (29 -> 32).
file: `benchmarking-new-models-on-slop-code-bench.md`
> | Opus 5.5 | 28 → 25 | 145 → 141 | 4.22x |
> | GPT-6 SOL | 30 → 26 | 133 → 134 | 2.11x |
> | GPT-6 Astra | 29 → 32 | 130 → 136 | 2.91x |
file: `benchmarking-new-models-on-slop-code-bench.md`
> This doesn't prove that more reasoning hurts coding. It says **higher effort was not a reliable way to buy more strict passes in these runs**. One campaign per setting can't tell me how much is run-to-run variation.
limits: one campaign per setting, so run-to-run variation is unknown; "These single runs don't isolate effort as the cause"; three complete pairs only.

### 8. finding: Slop-rule line coverage did not track correctness: Opus XHigh had the lowest coverage (77.75%) yet fewer strict passes than Opus Medium (94.25%, 92.90% after filtering scratch `_work` files), on 28 matched problems.
file: `benchmarking-new-models-on-slop-code-bench.md`
> Opus XHigh has the lowest slop percentage at **77.75%**, versus **94.25%** for Opus Medium. Interestingly, once again, the xhigh version has fewer strict passes: 25 versus 28.
file: `benchmarking-new-models-on-slop-code-bench.md`
> These figures cover **the same 28 problems for all ten completed runs**, not all 36 problems.
file: `benchmarking-new-models-on-slop-code-bench.md`
> Its total drops from **216,881 to 175,616 source lines**, and slop-presence drops to **92.90%**.
limits: 28 of 36 problems (scanner could not measure eight); SLOC-weighted totals, unlike the earlier posts which averaged per-problem percentages; the linter battery was built from agent PRs before March/May 2026 and may miss newer models' patterns; author elsewhere calls the rules "a bit over-aggressive".

### 9. finding: On a 3-problem, 17-checkpoint SlopCodeBench subset with a fresh context per checkpoint in Claude Code, Opus 5 got 4/17 strict passes vs 1/17 for Opus 4.8 and Sonnet 5, while writing 29,065 source lines (51% tests) against roughly 9,000 each.
file: `benchmarking-opus-5-on-slop-code-bench.md`
> as far as strict passes go, Opus 5 got four of them (24% pass rate) (the first three ck of circuit_eval, plus database_migration ck1). 
file: `benchmarking-opus-5-on-slop-code-bench.md`
> i had claude pick out 3 problems from the repo, 17 checkpoints total, a mix of easy/medium/hard labeled problems:
file: `benchmarking-opus-5-on-slop-code-bench.md`
> ![strict pass rate — opus 5 at 4 of 17, opus 4.8 and sonnet 5 at 1 of 17 each, against the paper's opus 4.6 at 17% and gpt-5.4 at 11%](images/scb-strict.png)
file: `benchmarking-opus-5-on-slop-code-bench.md`
> and then I ran them across all three models, in parallel, with a fresh context window per checkpoint. All models got the same prompts and ran in the claude code harness.
file: `benchmarking-opus-5-on-slop-code-bench.md`
> ![source lines written — opus 5 wrote 29,065 against roughly 9,000 each for the other two](images/scb-volume.png)
file: `benchmarking-opus-5-on-slop-code-bench.md`
> ![the same source lines split into production and test code — opus 5 is 51% tests, opus 4.8 is 11%, sonnet 5 is 24%](images/scb-testsplit.png)
limits: 3 problems picked by Claude, single run; the text also states "23% pass rate" for the same 4/17; the later post says subset results are not comparable with the full benchmark.

### 10. idea: Measure maintainability by handoff: have a frontier model build checkpoints 1..N and a weaker model attempt N+1, scoring the strong model by whether its codebase is easy for another agent to change (proposed, not yet run).
file: `benchmarking-opus-5-on-slop-code-bench.md`
> I think any even better signal that we can hope to get from a model that is *really* good at maintaining a codebase, is that we could try having a frontier model like opus 5, fable 5, or gpt-5.6-sol write the first N checkpoints, and see if a dumber model like sonnet 5 or gpt-5.6-terra can implement checkpoint N+1. 
file: `benchmarking-sol-fable-kimi-on-slop-code-bench.md`
> I haven't made progress on this part ([where does the time go!?](./side-quests/where-does-the-time-go.md)), but the idea is to have a small dumb model try each checkpoint.

### 11. instance: Front-loaded alignment before agent coding: product review, system architecture, then program design as call-stack trees, file-tree diffs and type signatures, then vertical slices reviewed 1-3 at a time; about 40% of tasks are still one-shot. (unmeasured)
file: `wsff.md`
> But what I see working well is that before anyone (human or agent) writes the implementation, we go a level down from architecture into the **shape of code**: the types, the method signatures, the program layout, and the call stacks.
file: `wsff.md`
> - ~40% of tasks get oneshot or oneshot w/ 1-2 rounds of light feedback
file: `wsff.md`
> And in most cases, I'll send off a model to do 1-3 slices at a time, and review the code as I go. It's a lot easier to resteer early on, whether it's the internals or the actual functionality, than to end up on the other side of 2k+ lines of code with no idea what's broken.
