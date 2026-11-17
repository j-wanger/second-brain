---
repo: kayba-ai__agentic-context-engine
url: https://github.com/kayba-ai/agentic-context-engine
commit: 3a319831785ede6ba4a3a4002756233095c59e17
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/design/ACE_DECISIONS.md, docs/design/RR_DESIGN.md, docs/concepts/insight-levels.md, benchmarks/README.md, benchmarks/tasks/tau_bench/CLAUDE.md, ace/core/recursive_agent.py, ace/core/sandbox.py, ace/steps/agent.py, ace/steps/deduplicate.py, ace/protocols/deduplication.py, ace/implementations/skill_rendering.py, ace/implementations/sm_tools.py, ace/implementations/rr/tools.py]
---
An implementation of Agentic Context Engineering (ACE): agents learn from experience by keeping a persistent "Skillbook" of strategies that is injected into the agent prompt, with a Reflector that analyses execution traces and a SkillManager agent that adds, updates, tags and removes strategies.

## Items

### 1. technique: Two-tier compaction on context overflow: first replace all but the 3 most recent tool results with a placeholder; only if nothing was cleared, LLM-summarize (capped at 3 rounds) and continue with "do not repeat work".
file: `ace/core/recursive_agent.py`
> def microcompact(
>     messages: list,
>     keep_recent: int,
>     tool_names: tuple[str, ...],
>     placeholder: str = "[cleared — use tools to re-inspect if needed]",
> ) -> list:
file: `ace/core/recursive_agent.py`
>     max_compactions: int = 3
>     microcompact_keep_recent: int = 3
file: `ace/core/recursive_agent.py`
>             f"Your conversation was compacted ({compaction_count} time(s)). "
>             "Do NOT repeat work already completed. Continue."
file: `docs/design/RR_DESIGN.md`
>     - Save pre-compaction context to sandbox `history` variable

### 2. technique: Token budget is separated from context pressure: exhausting the 500_000-token or 50-request budget ends the run with a fallback output; a context-window hit triggers compaction instead.
file: `ace/core/recursive_agent.py`
>     max_tokens: int = 500_000
>     max_requests: int = 50
file: `ace/core/recursive_agent.py`
>                 if is_budget_exhausted(
>                     usage_limits,
>                     cumulative_usage,
>                     cost_budget=config.max_tokens,
>                 ):
>                     raise BudgetExhausted(
file: `docs/design/RR_DESIGN.md`
> 1. `RRStep._build_budget_exhausted_output()` constructs a `ReflectorOutput` with `raw["timeout"] = True`.

### 3. technique: Recursive sub-agent sessions get their own sandbox and max(10_000, remaining tokens x 0.5); at max depth 2 the recurse tool is not registered, so the agent must analyse directly.
file: `ace/core/recursive_agent.py`
>         child_token_budget = max(10_000, int(remaining * cfg.child_budget_fraction))
file: `ace/core/recursive_agent.py`
>     child_budget_fraction: float = 0.5
file: `docs/design/RR_DESIGN.md`
> | `max_depth` | `2` | Max recursion depth. At max depth, `recurse` tool is not registered. |

### 4. technique: The trace-analysing Reflector works by writing Python against the trace in a persistent exec sandbox; code errors come back as a retry ("Fix the bug"), and an output validator rejects a final answer until code has run at least once.
file: `ace/core/recursive_agent.py`
>             raise ModelRetry(
>                 f"{stdout_ctx}Code error:\n{error_msg}\n\nFix the bug and try again."
>             )
file: `ace/implementations/rr/tools.py`
>         if ctx.deps.iteration < 1:
>             raise ModelRetry(
>                 "You haven't explored the data enough. "
>                 "Use execute_code first, then provide your final answer."
>             )
file: `docs/design/RR_DESIGN.md`
> **Not a security sandbox.** Restricts builtins as defence-in-depth but relies on trusting the LLM not to generate malicious code.

### 5. technique: Strategy attribution by injection, not citation: the agent step records every skill rendered into the prompt and bumps its used_count; the SkillManager then tags each as helpful/harmful/neutral. Citation scanning was dropped as fragile and biased.
file: `ace/steps/agent.py`
>         injected_ids = tuple(s.id for s in self.skillbook.skills())
file: `ace/steps/agent.py`
>         self.skillbook.mark_used(injected_ids)
file: `docs/design/ACE_DECISIONS.md`
> **Injection is ground truth; citation dropped.**
> Earlier the Agent "cited" skills by writing `[skill-id]` markers in its reasoning, the Reflector scanned the text to produce `skill_tags`, and the SkillManager consumed those tags. Rejected — citation scanning does not scale: it is fragile (regex over free-form text), biased (agents forget to cite skills they used), and asks the Reflector to dictate downstream state mutation.
file: `docs/design/RR_DESIGN.md`
> 1. Scans trace text for skill ID citations (`[section-NNNNN]`)

### 6. technique: The memory curator is an agent with atomic mutation tools (add/update/remove/tag) plus read-only search, acting on the live store, replacing a one-shot plan-then-apply that could not inspect the store or dedupe before adding.
file: `ace/implementations/sm_tools.py`
>     def add_skill(
>         ctx: RunContext[SMDeps],
>         section: str,
>         issue: str,
>         keywords: list[str],
>         insight: str | None = None,
>     ) -> dict[str, Any]:
file: `docs/design/ACE_DECISIONS.md`
> **SkillManager mutates directly; Reflector is analysis-only.**

### 7. technique: Skill search for the curator and reflector fuses BM25 and embedding rankings by reciprocal rank fusion (k=60), adds 0.25 per matching keyword, returns top 5.
file: `ace/implementations/skill_rendering.py`
> RRF_K = 60
file: `ace/implementations/skill_rendering.py`
>         fused_scores[skill.id] += 1.0 / (RRF_K + rank)
file: `ace/implementations/skill_rendering.py`
>                 fused_scores[skill.id] += 0.25 * overlap
file: `ace/implementations/skill_rendering.py`
>     top_k: int = 5,

### 8. technique: Similar strategies are consolidated by an embedding-similarity pass (threshold 0.85, within section) that runs only every 10 samples because it is O(n^2).
file: `ace/protocols/deduplication.py`
>     similarity_threshold: float = 0.85
>     min_pairs_to_report: int = 1
>     within_section_only: bool = True
file: `ace/steps/deduplicate.py`
>         interval: int = 10,
file: `ace/steps/deduplicate.py`
>     skip most invocations.  Deduplication involves O(n^2) similarity
>     comparisons, so running on every sample would be expensive.

### 9. finding: On tau2-bench airline with a Claude Haiku 4.5 agent, 15 strategies learned on the train split without reward signals doubled pass^4 on the held-out test split.
file: `README.md`
> [tau2-bench](https://github.com/sierra-research/tau2-bench) by Sierra Research: airline domain tasks requiring tool use and policy adherence. Claude Haiku 4.5 agent, strategies learned on the train split with no reward signals, evaluated on the held-out test split.
file: `README.md`
> *pass^k = probability all k independent attempts succeed. ACE doubles consistency at pass^4 with 15 learned strategies.*
file: `benchmarks/tasks/tau_bench/CLAUDE.md`
> - Task splits: train=30, test=20 for airline. Use `test` split to match leaderboard.
limits: absolute pass^k values only in a chart image; test split of 20 airline tasks; one model; no seeds or variance reported in text.

### 10. finding: On tau-bench, using the wrong user-simulator model gives about 50% lower scores; the stated setup is simulator gpt-4.1-2025-04-14, max_steps=200, temperature 0, seed 300, k=4.
file: `benchmarks/tasks/tau_bench/CLAUDE.md`
> - **User simulator must be `gpt-4.1-2025-04-14`** — wrong model gives ~50% lower scores.
> - **max_steps=200** — lower values cause tasks to fail early.
> - **Temperature 0**, **seed 300**, **k=4** for reproducibility matching the leaderboard.
limits: none stated (no runs or models listed for the ~50% figure).

### 11. finding: Rendering the strategy store in TOON (tab-delimited, internal metadata dropped) instead of markdown gave 16-62% token reduction.
file: `CHANGELOG.md`
>   - **Reason**: 16-62% token savings for improved scalability and reduced inference costs
file: `CHANGELOG.md`
>   - **Details**: Uses tab delimiters and excludes internal metadata (created_at, updated_at)
limits: none stated; the current code renders skills as XML `<strategy>` elements (`ace/implementations/skill_rendering.py`), so the TOON change appears superseded.

### 12. finding: With ACE, Claude Code translated the library from Python to TypeScript in about 4 hours, 119 commits, about 14,000 lines, 0 build errors, at about $1.50 learning cost.
file: `README.md`
> | Duration | ~4 hours |
> | Commits | 119 |
> | Lines written | ~14,000 |
> | Build errors | 0 |
> | Tests | All passing |
> | Learning cost | ~$1.50 |
limits: single run; no baseline without ACE reported.

### 13. instance: Samples are kept independent; the strategy store is the only cross-sample state, and a rolling window of recent reflections was rejected for complexity with concurrent workers (unmeasured).
file: `docs/design/ACE_DECISIONS.md`
> A rolling window of recent reflections that persists across samples was considered, with variants: on the runner, on `StepContext`, on step instances, via a shared mediator object. All rejected — each sample should be independent. The only cross-sample coupling is the skillbook itself.

### 14. instance: Traces are not forced into a typed schema; the reflector receives whatever shape the framework produced and makes sense of it (unmeasured).
file: `docs/design/ACE_DECISIONS.md`
> Instead, `ctx.trace` is `object | None` and the Reflector makes sense of whatever it receives.
