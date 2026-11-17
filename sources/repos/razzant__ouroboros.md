---
repo: razzant__ouroboros
url: https://github.com/razzant/ouroboros
commit: add0ce3296c722ef99a536c52f8dcddf36494b36
studied: 2026-11-16
files_read: [README.md, BIBLE.md, docs/architecture/06-agent-core.md, ouroboros/context_window.py, ouroboros/memory_floor.py, ouroboros/llm_messages.py, devtools/benchmarks/terminal_bench/README.md, devtools/benchmarks/terminal_bench/METHODOLOGY.md, devtools/benchmarks/swe_bench_pro/CONTAMINATION_AUDIT.md, devtools/benchmarks/continual_learning/README.md, devtools/benchmarks/gaia/METHODOLOGY.md]
---
A large self-modifying, long-lived general-purpose agent runtime (desktop and headless) with durable memory, a subagent swarm, multi-seat review of its own changes, and a benchmark harness for Terminal-Bench, OSWorld, SWE-bench Pro, GAIA and CL-Bench.

## Items

### 1. finding: Same model in a different harness scores differently: Ouroboros 86.74% vs Claude Code 83.8% on TB 2.1 (Opus-5 high); 84.3% vs Codex CLI 83.1% (GPT-5.5); ties on SWE-bench Pro (58.2% vs 59.4%) and GAIA (129/165 vs 131/165)
file: `README.md`
> Ouroboros has reproducible self-reported state-of-the-art results on Terminal-Bench 2.1, OSWorld-Verified, and CL-Bench. In those model-matched results, it leads Codex, Claude Code, Cursor, and Hermes. The public SWE-bench Pro matched pair is a statistical tie with Codex CLI. A separate GAIA campaign reports 129/165 for Ouroboros and 131/165 for Claude Code, with strict pass@1 at 128/165 for both; its scrubbed trace capsule is still pending. Upstream review can take time, so open submissions are marked without delaying publication. Read every row as model plus harness because the same model can score differently inside a different harness.
file: `README.md`
> | Terminal-Bench 2.1 | Claude Opus-5 high | **86.74%** after zeroing one disclosed reward-hack trial (raw: 86.97%) | Claude Code + Fable 5: 83.8% | Self-reported; community submissions closed | [submission](https://github.com/harbor-framework/terminal-bench-2-1/pull/175) · [run](https://hub.harborframework.com/jobs/2b145543-edeb-4a3b-b46f-4800310f1182) |
> | Terminal-Bench 2.1 | Claude Opus-4.8 high | **80.22%** | Claude Code: 78.9% | Self-reported, public run | [run](https://hub.harborframework.com/jobs/4b8e244f-8ab0-4d28-8218-7cf346282faa) |
> | Terminal-Bench 2.1 | GPT-5.5 | **84.3%** | Codex CLI: 83.1% | Self-reported, public run | [run](https://hub.harborframework.com/jobs/f02fd019-23e1-495f-af0a-ebd9a65f3079) |
file: `README.md`
> | SWE-bench Pro | GPT-5.6-luna | 58.2% | Codex CLI: 59.4%, with no significant difference | Self-reported, matched traces | [matched-pair traces](https://huggingface.co/datasets/razzant/swepro-luna-matched-pair) |
> | GAIA | Claude Sonnet-5 | 129/165, 78.2% | Claude Code: 131/165, 79.4%; strict pass@1 was 128/165 for both | Self-reported, scrubbed trace capsule pending | [methodology](devtools/benchmarks/gaia/METHODOLOGY.md) |
limits: all self-reported by the harness authors; TB 2.1 Opus-5 figure is after zeroing one reward-hack trial (raw 86.97%); comparison harness rows pair with a different reported model in the Opus-5 row ("Claude Code + Fable 5"); GAIA trace capsule pending; SWE-bench Pro difference stated as not significant; TB runs use k >= 5 trials per task per the README.

### 2. finding: An LLM safety check on every tool call was 34% of all LLM calls in a k=5 Terminal-Bench run; inside an isolated jail the harness switches to "light" mode, keeping the LLM check for integration tools only
file: `devtools/benchmarks/terminal_bench/README.md`
> - `OUROBOROS_SAFETY_MODE=light` — the jail is isolated; the LLM safety pass
>   was 34% of all LLM calls in the k=5 run while the deterministic guards do
>   the actual protecting. Light keeps the LLM check for integration tools only.
limits: one k=5 run; model and task count for that run not stated in this passage; no success-rate effect of the change reported.

### 3. technique: Split the system prompt into byte-stable leading blocks (governance, identity) sent as separate system items and put mutable knowledge into one later notice message, so each round's request extends the previous one and the prefix cache hits
file: `ouroboros/llm_messages.py`
>     Each kept block becomes its own system message; the remaining non-empty text blocks
>     become ONE ``[SYSTEM NOTICE]`` message with a byte-stable provenance header: a user
>     message right before the task (``before_task``) or a developer message right after
>     the first user message (``after_task``). A pure function of the canonical messages
>     (never mutated), so round N+1's copy extends round N's and the prospective wrap-up
>     candidate equals the send.
file: `docs/architecture/06-agent-core.md`
> Caching is stable-first: governance before mutable evidence; reviews disclose that boundary, keeping untrusted payloads out.

### 4. finding: The stable-prefix split let the next conversation's first round read 198,797 of 393,676 input tokens from cache instead of 0 (openai/gpt-6-sol)
file: `ouroboros/llm_messages.py`
>     candidate equals the send. Measured 2026-09-25 on ``openai/gpt-6-sol``: the next
>     conversation's first round read 198,797 of 393,676 tokens from cache instead of 0.
limits: a single measured request on one model on one date; no repeat count stated.

### 5. technique: Learn each route's real context window from observed acceptances and refusals: usable input = min(I, T−R); acceptances only raise a lower bound, a numbered refusal caps the limit until a larger later acceptance or a 24-hour TTL
file: `ouroboros/context_window.py`
> Acceptances are lower bounds, never evidence of room for a reply. A numbered
> refusal constrains planning until a later larger acceptance or evidence expiry.
file: `ouroboros/context_window.py`
>     def usable(self) -> Optional[int]:
>         limits = ([self.input.tokens] if self.input else []) + (
>             [max(0, self.total.tokens - self.reserve)] if self.total else [])
>         return min(limits) if limits else None
file: `docs/architecture/06-agent-core.md`
> Tool-less forced finalization skips this admission. Durable exact-route/account acceptance raises planning lower bounds, never proves reply room. A numbered refusal caps, never raises, its kind of limit until a larger later acceptance or the 24-hour TTL; unnumbered errors add none.

### 6. technique: Memory is fitted to the window by an ordered degradation ladder: each memory element has a whole form and a short pointer form, and under a physical token deficit elements are swapped to pointers in a fixed rung order, oldest first
file: `ouroboros/memory_floor.py`
> """One start allowance and an ordered walk over an immutable memory snapshot.
> 
> After the start, only a physical deficit narrows the selected forms. Owner rows
> without carried commitments may spend the work room, but never silently disappear.
> """
file: `ouroboros/memory_floor.py`
> LADDER = ("F1", "F1b", "F6r", "F6", "F6a", "F3", "F2", "F4", "F7p", "F7", "F5")
file: `ouroboros/memory_floor.py`
> def floor_elements(snapshot: mv.MemoryViewSnapshot) -> List[Tuple[str, str, str, str]]:
>     """Ordered addressable forms, oldest first. Core and governing words have no rung."""

### 7. instance: A single-model benchmark claim requires pinning the reviewer and the light helper model to the solve model, since review findings re-enter the measured agent's context (unmeasured)
file: `devtools/benchmarks/terminal_bench/README.md`
> a TB run claims a SINGLE-MODEL measurement, so the result-review findings —
> which re-enter the measured agent's context before the answer is delivered —
> must come from the same model. Substituting a stronger/different reviewer would smuggle a second
> reasoning model into the scaffold and invalidate the single-model claim; the
> lone low-effort reviewer slot keeps review ON (part of the measured harness)
> without reviewer diversity.

### 8. instance: Giving the agent web/search tools during a benchmark is treated as a reward-hacking exposure (looking up reference solutions), kept off for leaderboard runs, and passing trials are swept by an LLM reward-hacking judge (unmeasured)
file: `devtools/benchmarks/terminal_bench/README.md`
> `--allow-agent-web` exposes Ouroboros's first-class web/search/browser tools. That is
> a scaffold change with reward-hacking risk (TB site/GitHub/online solution lookups),
> so keep it OFF for leaderboard-faithful runs and disclose it for local experiments.
file: `devtools/benchmarks/terminal_bench/README.md`
> maintainer runs `/judge` (LLM reward-hacking review over every passing trial's

### 9. instance: Benchmark defects (task spec contradicting gold tests) are audited and documented separately, never used to adjust the raw headline score (unmeasured)
file: `devtools/benchmarks/swe_bench_pro/CONTAMINATION_AUDIT.md`
> **This file never changes a score.** It is a secondary, human-readable audit of
> SWE-bench Pro instances whose published task spec is internally inconsistent with
> its own gold patch/tests. The **raw Pass@1 headline** printed by `grade_pro.py`
> (`[headline] RAW Pass@1: N/M`) is the SOLE reported metric and is **not adjusted**
> by anything here.

### 10. idea: Semantic decisions (what to plan, delegate, conclude) belong to the model via prompts; code should transport facts and enforce explicit invariants, not imitate judgment with keywords, regexes, thresholds or fixed workflows
file: `BIBLE.md`
> Semantic decisions — what to say, pursue, plan, delegate and conclude —
> belong to the mind. Code transports dialogue, exposes facts and capabilities,
> and enforces the applicable explicit invariants; it does not impersonate
> judgment with keywords, regexes, thresholds, timers, counters, canned replies or fixed workflows.

### 11. idea: For a self-improving agent, a reminder or written lesson is not a fix; recurring failures of one class point to tooling or structure, and the repair should target the invariant, not the incident
file: `BIBLE.md`
> - **Discipline is not a fix.** A reminder holds a matter open; it does
>   not repair its cause. When reminders pile up for the same class and it
>   still recurs, the problem is tooling or structure: go one level deeper
>   — not the file, not the prompt, but the system that produces the
>   pattern.

### 12. instance: An owner kill switch sits outside the agent's principle hierarchy: no agent code, tool, prompt or argument may delay it, and only manual owner action resumes (unmeasured)
file: `BIBLE.md`
> No agent code, tool, prompt, or constitutional argument may prevent,
> delay, or circumvent panic execution. This is a non-negotiable safety
> constraint that exists outside the principle hierarchy.
