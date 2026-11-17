---
repo: huiminzeng__How_Do_AI_Agents_Waste_Your_Money
url: https://github.com/huiminzeng/How_Do_AI_Agents_Waste_Your_Money
commit: 22848d88c830e88354adbb387db95f979a67bfa7
studied: 2026-11-16
files_read: [README.md, SKILL.md, LLMaJ/README.md, LLMaJ/TAXONOMY.md, LLMaJ/evaluate.py, LLMaJ/llmaj/prompts/efficiency_prompt.py, LLMaJ/llmaj/prompts/efficiency_classes.py, LLMaJ/llmaj/prompts/utility_prompt.py, LLMaJ/llmaj/evaluate/efficiency.py, LLMaJ/llmaj/evaluate/judge.py, LLMaJ/llmaj/preprocess/duplicates.py, LLMaJ/llmaj/aggregate/context_waste.py, proxy/llm_cost_tracker/tracer/context.py, proxy/llm_cost_tracker/proxy/trace_logger.py]
---
A framework for measuring token waste in agent trajectories: a tracing proxy that records every model call across patched benchmarks and harnesses, and an LLM-as-a-Judge that marks removable spans, re-tokenised to billed tokens and dollars.

## Items

### 1. idea: Measure agent waste under a minimalism principle: content is waste if removable without losing useful work; separate strict waste (restate, duplicate-fetch, padding) from detours that were reasonable when attempted.
file: `LLMaJ/README.md`
> Waste is defined by a minimalism principle: an agent trajectory should contain no more
> generated content than is necessary to preserve the useful work the task requires, so
> content is waste when it can be removed without eliminating useful work.
file: `LLMaJ/README.md`
> Restate, Duplicate-Fetch and Padding are **strict waste**: they can be removed without
> eliminating useful work, so they are directly avoidable. Detours are reported separately,
> because exploration is sometimes necessary

### 2. technique: Span-marking judge: it quotes every removable stretch (up to 40 per stream) verbatim with a kind; unmarked text is a literal claim of necessity that must name the later round depending on it; unlocatable quotes count as fabrications.
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> Copy the text word for word: quotes are located in the source, and one that
> cannot be found is recorded as a fabrication rather than a finding.
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> Whatever you do not mark is your claim that those characters were load-bearing,
> and it is read literally. Two fields state it:
file: `LLMaJ/llmaj/prompts/efficiency_classes.py`
> MAX_SPANS = 40
file: `LLMaJ/llmaj/evaluate/efficiency.py`
>     A quote that cannot be located contributes nothing: it is a fabrication,
>     and counting it would let one inflate the score.

### 3. finding: Exact quote matching overstated judge fabrication: 2.12% of spans, rising 0.7% to 5.6% with trajectory length, but 84% was tidied punctuation/whitespace; real rate 0.18%. Fuzzy threshold 0.90 gave 100% sensitivity, 1.1% false accept.
file: `LLMaJ/llmaj/evaluate/efficiency.py`
> #: 0.90 is where the two controls separate. Verified quotes matched against
> #: their own stream: 100% at >=0.95, median 1.000 (n=2,437). The same quotes
> #: matched against a DIFFERENT turn of the same stream: 1.1% at >=0.90, median
> #: 0.180 (n=2,365) - and those are text that genuinely repeats across turns, so
> #: the quote is still in the trajectory. Sensitivity 100%, false accept 1.1%.
> #:
> #: Why this matters more than it looks: at exact matching the fabrication rate
> #: read 2.12% of all spans and rose with trajectory length, 0.7% -> 5.6%, which
> #: looks exactly like a judge that reconstructs from memory on long inputs. 84%
> #: of it was punctuation and whitespace the judge tidied while copying. The real
> #: rate is 0.18%.
limits: measured on the 386 quotes exact matching rejected across 20 cells; controls n=2,437 and n=2,365; judge model not named in this comment.

### 4. finding: Clipping what the judge sees understates measured waste: render caps of 1,000 and 2,000 characters on visible/action streams understated waste by 0.2% to 9.3% of characters, so those caps were raised to 8000.
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> #: `visible` and `action` are at the storage cap, so nothing the agent produced
> #: is hidden from the judge. At 1,000 and 2,000 the audit of those two streams
> #: was incomplete in a way the totals did not show: text past
> #: the cap entered the denominator and could never be marked, so waste was
> #: understated by 0.2% to 9.3% of characters depending on the agent, worst on
> #: visible. Measured across all four agents and three cells.
> #:
> #: `received` and `reasoning` stay clipped, for different reasons. Received text
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> RENDER_CAPS = {"received": 1200, "reasoning": 8000, "visible": 8000,
>                "action": 8000}
limits: four agents, three cells; reasoning cap of 8000 kept although "the cap has not been shown to bind".

### 5. technique: Duplicate tool calls are found mechanically (same call, same normalised response, only tool output in between) and hidden from the judge, so the judge's duplicate-fetch marking can be scored for recall and precision.
file: `LLMaJ/llmaj/preprocess/duplicates.py`
> The one waste kind that does not need judgement: if the same call goes out twice
> and the same bytes come back, the second response added nothing to the context.
> No model opinion is involved, so this is ground truth - and it is deliberately
> NOT shown to the judge. `duplicate-fetch` is a span kind the judge is asked to
> mark on its own, and keeping this hidden makes it the only kind whose marking can
> be scored for recall and precision. Every other kind we can only read.
file: `LLMaJ/llmaj/preprocess/duplicates.py`
> #: Deliberately narrow. A looser version that also collapsed any 6+ digit number
> #: was tested and matched ZERO additional cases, so it bought nothing and could
> #: have erased a real change - an order total, a reservation id, a count. The
> #: rule is that a substitution must be provably information-free, not merely
> #: convenient.

### 6. finding: Exact duplicate tool fetches are rare: on kimi-k3/tau2, 32 repeats in 29 of 656 trajectories, 27,611 characters re-entering context, 0.7% of 4,563 calls.
file: `LLMaJ/llmaj/preprocess/duplicates.py`
> Measured on kimi-k3/tau2 (656 trajectories, 4,563 calls that got a
> response): 32 repeats in 29 trajectories, 27,611 characters of identical response
> re-entering the context. 0.7% of calls. Small, and reported anyway - the point is
> a list of what was wasted, not a ranking of what wasted most.
limits: one model (kimi-k3), one benchmark (tau2).

### 7. technique: The reasoning-state judge sees only what the model saw before reasoning; the prompt builder never reads round number, benchmark, outgoing tool call or outcome, so labels cannot be primed by outcome or position.
file: `LLMaJ/llmaj/prompts/utility_prompt.py`
> Enforces the show/withhold rule of TAXONOMY.md 3.1. The withholding is the part
> that matters and it is enforced structurally: this module receives a Turn and
> emits a string, and it simply never reads `round`, the benchmark, or anything
> about what happened after the turn.
file: `LLMaJ/TAXONOMY.md`
> - **Outgoing tool call.** Two reasons. It is reserved as the independent cross-check
>   below, which is destroyed if the judge sees it. And a judge that sees the turn end in a
>   write will label `MUTATE` regardless of what the reasoning says — that is labelling by
>   outcome, not by reasoning, and it would manufacture agreement with the cross-check.

### 8. technique: The agent's standing instructions are shown to the judge in full, never truncated, so "already in the context" restatement is checkable; received tool text is clipped at 1200 characters.
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> #: Shown in full, never truncated. A policy clipped in the middle makes "is this
> #: sentence already in the context" unanswerable for everything after the cut,
> #: which is worse than not showing it: the judge would grade half the document as
> #: absent. 8,033 characters is about 2,000 tokens, sent once per trajectory.
file: `LLMaJ/llmaj/prompts/efficiency_prompt.py`
> RENDER_CAPS = {"received": 1200, "reasoning": 8000, "visible": 8000,

### 9. finding: Returned "thinking" text is not always the chain: Gemini 3.1 Pro thought text varied P95/P5 = 4.1 chars-per-billed-token vs 1.5 for its visible text (K3: 1.8); three identical calls returned 2080, 2960 and 2 characters for 1059, 1065, 1196 billed tokens.
file: `LLMaJ/TAXONOMY.md`
> - **Spread, not median, is the test.** chars-per-billed-token has P95/P5 = 4.1 for
>   gemini thought text against 1.5 for its own visible text. A median alone is
>   misleading here — the median of that ratio happens to land near 4.
> - **The same measure clears K3.** K3 thought text has P95/P5 = 1.8, tighter than its own
>   visible-text baseline of 2.5. K3 text length tracks the billed count; gemini's does not.
> - **Reproduced directly.** Three identical `include_thoughts=True` calls to
>   gemini-3.1-pro returned thought parts of 2080, 2960 and **2** characters while billing
>   1059, 1065 and 1196 thinking tokens. The 2-character case is the limit of the same
>   behaviour, not a separate bug.
file: `LLMaJ/TAXONOMY.md`
> Cross-model comparison is deliberately absent. gpt-5.6-terra and gemini-3.1-pro return a
> *summary* of their reasoning rather than the chain, and claude-sonnet-5 returns an empty
> thinking block with a signature and nothing else
limits: 12 sampled calls for the visible-text reconciliation; 5,700 Gemini calls for the 0.5% no-text rate; TAXONOMY.md states "Nothing here is implemented yet" for the labelling it specifies.

### 10. finding: Kimi K3 reasons on fewer turns as a trajectory goes on: the share of turns that think falls from 100% at round 1 to 8% by round 16; 59% of tau2 turns carry no reasoning text vs 1% on swe_bench.
file: `LLMaJ/TAXONOMY.md`
> round-dependent: K3's share of turns that think at all falls monotonically from 100% at
> round 1 to 8% by round 16. Any state distribution reported without conditioning on round
> is confounded by that decay.
file: `LLMaJ/TAXONOMY.md`
> 59% of K3's tau2 turns emit 1–5 tokens and no text; on swe_bench it is 1%. These are not
> missing data — `reasoning_tokens` is present on 100% of calls, and the 1–5 tokens are the
> structural overhead of an empty thinking block. The model chose not to reason.
limits: one model (kimi-k3); four benchmarks, 2,139 trajectories; claw_eval counts still rising at time of writing.

### 11. instance: Per-judge results are primary, multiple vendors judge, and a judge must not label its own model's traces (unmeasured); note evaluate.py defaults the judge to kimi-k3 while the subject traces are K3's.
file: `LLMaJ/TAXONOMY.md`
> - **A judge must not label its own traces.** The traces are Kimi K3's; a K3 judge is
>   excluded to avoid self-preference.
file: `LLMaJ/evaluate.py`
>     ap.add_argument("--judge", default="kimi-k3",

### 12. technique: Cost tracing by routing every agent call through a proxy that tags a trace header; a process-wide base context is read from an env var because ContextVar scopes do not reach thread-pool workers.
file: `proxy/llm_cost_tracker/tracer/context.py`
> #: Runners are frequently parallelised with a thread pool (tau2 uses
> #: ``ThreadPoolExecutor``), and ``ContextVar`` values do not propagate into pool
> #: worker threads. A scope entered in the launcher would therefore vanish for
> #: every parallel task. Reading a baseline from the environment is immune to
> #: that: it is process-wide, so it reaches calls made from any thread.
file: `README.md`
> `llm_cost_tracker.tracer` import that stamps a trace header (benchmark, domain, model,
> run id, task id) on every outgoing call, point the agent's client at the proxy, and
> nothing else: no prompt, tool or scoring change.
