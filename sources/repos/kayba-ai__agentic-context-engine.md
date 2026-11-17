---
repo: kayba-ai__agentic-context-engine
url: https://github.com/kayba-ai/agentic-context-engine
commit: 3a319831785ede6ba4a3a4002756233095c59e17
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, docs/design/ACE_DECISIONS.md, docs/design/RR_DESIGN.md, docs/concepts/insight-levels.md, benchmarks/README.md, benchmarks/tasks/tau_bench/CLAUDE.md, ace/core/recursive_agent.py, ace/core/sandbox.py, ace/steps/agent.py, ace/steps/deduplicate.py, ace/protocols/deduplication.py, ace/implementations/skill_rendering.py, ace/implementations/sm_tools.py, ace/implementations/rr/tools.py, docs/design/SKILLBOOK_V2_PLAN.md, agent-guides/plan-sm-rewrite-v3.md, docs/design/PIPELINE_DESIGN.md, docs/design/ACE_ARCHITECTURE.md, docs/concepts/skillbook.md, docs/concepts/roles.md, docs/concepts/updates.md, docs/guides/async-learning.md, docs/guides/prompts.md, docs/integrations/claude-code.md, examples/agentic-system-prompting/README.md, examples/agentic-system-prompting/skills_20260318_150822.md, ace/core/skillbook.py, ace/core/metered_model.py, ace/steps/reflect.py, ace/steps/update.py, ace/steps/rr_step.py, ace/implementations/prompts.py, ace/implementations/rr/prompts.py, ace/implementations/rr/config.py, ace/deduplication/prompts.py, ace/deduplication/operations.py, ace/integrations/claude_code.py, ace/cli/commands/kayba-agent-instructions.md, ace/cli/skills/kayba-pipeline/SKILL.md, ace/cli/skills/kayba-pipeline/stage-3-metrics/SKILL.md, ace/cli/skills/kayba-pipeline/stage-4-rubric/SKILL.md, ace/cli/skills/kayba-pipeline/stage-5-action-plan/SKILL.md, ace/cli/skills/kayba-pipeline/stage-7-fixer/SKILL.md, .claude/commands/benchmark.md]
deepened: 2026-11-16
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

### 15. technique: Learned skills are split into `context` (what the agent should do; insight required) and `harness` (runtime or environment problems; insight optional); only the insight reaches the agent prompt, while issue and keywords serve retrieval and curation.
file: `ace/core/skillbook.py`
> SkillSection = Literal["context", "harness"]
file: `ace/core/skillbook.py`
>             if skill.section == "context" and not skill.insight:
>                 raise ValueError("context skills require a non-empty insight")
file: `ace/implementations/prompts.py`
> - `insight` is the only part of the skill that gets injected into the downstream \
> agent's prompt. It must be self-sufficient: it carries both the trigger condition \
> (when this applies) AND the action to take. Do NOT assume the agent will see `issue` \
> or `keywords` — they are retrieval / metadata only.

### 16. technique: The curator prompt fixes the shape of a learned rule: one trigger plus one imperative action in 15-50 words; compound multi-trigger rules are split into separate skills, and skills with the same action but different trigger surfaces are merged.
file: `ace/implementations/prompts.py`
> - `insight` shape: one trigger + one action. Structure your `insight` as \
> `<single trigger condition>, <single imperative action>`. 15–50 words. Imperative \
> voice. Positive framing by default; negation only for hard prohibitions paired with \
> the positive alternative. No hedging ("try to", "consider", "it may help").
file: `ace/implementations/prompts.py`
>   Two skills with the SAME action and only surface-different triggers are ONE skill, \
> not two.

### 17. technique: A generalization gate guards broad rules: the curator may write or widen a cross-domain skill only with at least 3 confirming instances across at least 2 domains, a runtime-filled slot, no API-specific names, and a verifiable trigger; otherwise skills stay narrow.
file: `ace/implementations/prompts.py`
>   1. ≥3 confirming surface instances exist across ≥2 distinct domains (visible via \
> search_skills).
>   2. The broad rule has ≥1 named slot the agent fills at runtime (e.g. `<scope>`, \
> `<api-name>`). Pure principles ("be careful with scope") fail.
>   3. The action references no API-specific names, fields, or error codes — if it does, \
> keep narrow.
>   4. The trigger has a verifiable runtime check (e.g. "does the user's stated scope \
> differ from the tool's documented scope?"). Vibe triggers ("when something feels off") \
> fail.
file: `docs/design/SKILLBOOK_V2_PLAN.md`
> - **Scope is emergent.** New issues start narrow; the SkillManager widens the scope text recursively as it sees the same issue recur across domains/traces. No separate scope field — widening = rewriting the `issue` prose.

### 18. technique: Effectiveness counters are evidence, not a removal rule: the curator tags only skills the reflection implicates, removes only on consistent evidence, removal is soft by default, and above 50 skills it prefers UPDATE over ADD.
file: `ace/implementations/prompts.py`
> A heavily-used skill can legitimately accumulate harmful_count while still being \
> net-positive. REMOVE only when the reflection's evidence shows the skill is \
> consistently misleading or unsalvageable.
file: `ace/implementations/prompts.py`
> If stats show skillbook > 50 skills, prioritize UPDATE over ADD and look for \
> merge opportunities around overlapping issue + insight pairs.
file: `ace/core/skillbook.py`
>         soft: bool = True,

### 19. technique: Every add, update, tag or soft-remove appends a provenance record (trace id, epoch, learning text) to the skill; any content change clears its embedding, kept in a disposable .npz sidecar so the JSON stays diffable.
file: `ace/core/skillbook.py`
>             if insight_source is not None:
>                 _append_unique_sources(
>                     skill.occurrences,
>                     coerce_insight_sources(insight_source),
>                 )
> 
>             skill.embedding = None
file: `docs/design/SKILLBOOK_V2_PLAN.md`
> - `skillbook.embeddings.npz` — `numpy.savez_compressed`, keyed by `skill_id`, float32. **Cache only.** Can be deleted and recomputed lazily.

### 20. technique: Learning runs off the agent's hot path: from the reflection step onward work moves to background threads (3 reflectors in parallel, 1 serialized memory writer), and agents read a live, eventually consistent skillbook view; the docs claim about 3x faster learning.
file: `ace/steps/reflect.py`
>     async_boundary = True
>     max_workers = 3
file: `ace/steps/update.py`
>     ``max_workers = 1`` because the SM reads the current skillbook state
>     and mutates it; concurrent calls would see stale state and race on
>     writes.
file: `docs/design/ACE_ARCHITECTURE.md`
> The trade-off is acceptable because (1) the skillbook is LLM prompt context where a few missing or extra skills have negligible impact, (2) serialising reads would eliminate the concurrency benefit, and (3) write steps already run with `max_workers = 1`.
file: `docs/guides/async-learning.md`
> This gives ~3x faster learning when the Reflector LLM calls run concurrently.

### 21. technique: The trace-analysis agent is told to save turns because each replays the whole conversation, to keep data in code, narration in a think tool and conclusions only in the final output, and to fan out self-contained child calls once a trace exceeds about 400k characters.
file: `ace/implementations/rr/prompts.py`
> - **Minimize turns.** Every turn replays the full conversation, so each tool call costs more than the last. Batch independent reads in one turn (parallel `execute_code` / `recurse` calls). Plan a small number of high-yield steps. Stop as soon as you have enough — do NOT keep verifying just because budget remains.
file: `ace/implementations/rr/prompts.py`
> IMPORTANT: Use `recurse` when the input trace is too large (more than roughly 400k chars) or sub-problem needs its own multi-step investigation. This will allow to fan-out the work and make it scalable.
file: `ace/core/sandbox.py`
>     for key, value in parent.namespace.items():
>         if key in infrastructure or key.startswith("_"):
>             continue
>         try:
>             sandbox.namespace[key] = copy.deepcopy(value)

### 22. technique: The trace analyser's large initial prompt (traces plus skillbook) is marked as a prompt-cache point with a 5-minute TTL by default, so the many turns of one analysis session reuse it.
file: `ace/implementations/rr/config.py`
>     cache_prompts: bool = True
>     cache_ttl: Literal["5m", "1h"] = "5m"
file: `ace/steps/rr_step.py`
>             prompt_payload = [initial_prompt, CachePoint(ttl=self.config.cache_ttl)]

### 23. technique: Token metering sits in a model wrapper that fires a usage callback after every request, including streamed ones once complete, so orchestrator, sub-agent and tool follow-up calls are all counted in one place; callback errors are logged, never raised.
file: `ace/core/metered_model.py`
> Using a ``WrapperModel`` gives metering at the framework's own boundary:
> every agent-driven LLM call — orchestrator turns, sub-agent runs, tool-call
> follow-ups — is metered from one place, with no per-call-site plumbing.
file: `ace/core/metered_model.py`
>             # Streamed usage is only final once iteration completes.
>             self._emit(stream.usage())

### 24. instance: Offline mode learns prompt rules from past conversations with a replay agent, then a human accepts or rejects each suggestion before it is turned into a system-prompt version (unmeasured).
file: `examples/agentic-system-prompting/README.md`
> **Use case:** Periodic automated system prompt revision. Feed historical data, let ACE analyze patterns, then have a human review and choose what to implement.
file: `ace/cli/commands/kayba-agent-instructions.md`
> kayba insights triage                    Accept/reject insights

### 25. instance: A shipped Claude Code skill runs trace-driven agent repair as 7 stages, each a sub-agent invoking its own skill: stages 1 and 2 run in parallel, a human gate defaults on, and the fixer takes a git checkpoint and does not re-score old traces (unmeasured).
file: `ace/cli/skills/kayba-pipeline/SKILL.md`
> If the user doesn't specify HITL, default to `true` (safe default).
file: `ace/cli/skills/kayba-pipeline/SKILL.md`
> Spawn two sub-agents in parallel using the Agent tool:
file: `ace/cli/skills/kayba-pipeline/stage-7-fixer/SKILL.md`
> Do NOT re-run `compute_baselines.py` as part of this stage. The baseline metrics were computed against the original traces, which reflect old agent behavior. Re-running against the same traces will show zero movement for prompt-only fixes and is misleading.

### 26. instance: Rules for metrics mined from agent traces: denominators under 5 are directional-only, 0% or 100% needs a justification, metrics sharing over 70% of events are merged, at most 3 iterations, and fabricated values are caught by comparing agent claims with the preceding tool response (unmeasured).
file: `ace/cli/skills/kayba-pipeline/stage-3-metrics/SKILL.md`
> 1. **No small-sample metrics in the priority set** — every metric used for priority ranking has denominator >= 5. Metrics with denominator < 5 are kept but labeled `"confidence": "directional-only"` and excluded from priority sorting.
> 2. **No unexplained extremes** — no metric reads 0% or 100% unless you can write a one-sentence justification (e.g., "0% is correct because the agent never calls send_certificate anywhere in the dataset"). Record the justification in the metric's `"extreme_justification"` field.
> 3. **No redundant pairs** — no two metrics share > 70% of their denominator events.
file: `ace/cli/skills/kayba-pipeline/stage-3-metrics/SKILL.md`
> This stage is iterative. You cycle through define → implement → run → review, with a hard cap of **3 iterations**.
file: `ace/cli/skills/kayba-pipeline/stage-3-metrics/SKILL.md`
> **Ground-truth comparison detectors** — agent claims a value (dollar amount, flight number, policy rule) in natural language, and the preceding tool response contains the actual value.

### 27. instance: Fixes from trace analysis are triaged by a code-vs-prompt tree (prompt fix if the agent had the tools, data and context; default to prompt when unsure) and ranked by Impact x Confidence x Tier Bonus / Risk, with a 1.5x bonus for leading metrics (unmeasured).
file: `ace/cli/skills/kayba-pipeline/stage-5-action-plan/SKILL.md`
> Q1: Can the agent fix this by following different instructions?
>     (Does it have the right tools, correct data in tool responses,
>      and sufficient context to behave correctly?)
file: `ace/cli/skills/kayba-pipeline/stage-5-action-plan/SKILL.md`
> Priority Score = Impact × Confidence × Tier Bonus ÷ Risk Factor
file: `ace/cli/skills/kayba-pipeline/stage-5-action-plan/SKILL.md`
> - **Tier Bonus** = leading metrics get a 1.5x multiplier (they validate adoption), lagging and quality get 1.0x.
file: `ace/cli/skills/kayba-pipeline/stage-4-rubric/SKILL.md`
> | **Leading** | Behaviors a single skill directly changes | Skill is adopted | If leading moves but lagging doesn't → skill adopted but not solving the right problem |

