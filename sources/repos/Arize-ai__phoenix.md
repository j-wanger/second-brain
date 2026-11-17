---
repo: Arize-ai__phoenix
url: https://github.com/Arize-ai/phoenix
commit: 84479fed05ad1e77405d207d25790806502cc629
studied: 2026-11-16
files_read: [README.md, AGENTS.md, evals/pxi/README.md, evals/pxi/thresholds.yaml, evals/pxi/gate.py, evals/harbor/README.md, skills/phoenix-evals/references/fundamentals-anti-patterns.md, skills/phoenix-evals/references/validation.md, skills/phoenix-error-analysis/SKILL.md, src/phoenix/server/agents/summarization.py, src/phoenix/server/agents/prompts/summarization/COMPACTION_PROMPT_INSTRUCTIONS.xml.j2, src/phoenix/server/agents/prompts/summarization/COMPACTION_MESSAGE.xml.j2, src/phoenix/server/api/routers/agents.py, src/phoenix/server/agents/capabilities/anthropic_prompt_cache.py, src/phoenix/server/agents/capabilities/native_tool_retry.py, src/phoenix/server/agents/capabilities/tools/internal/call_subagent.py, src/phoenix/server/agents/prompts/static/base/SUBAGENT_INSTRUCTIONS.xml, src/phoenix/server/agents/capabilities/tools/internal/bash.py, docs/phoenix/evaluation/pre-built-metrics.mdx, docs/phoenix/release-notes/09-2026/09-08-2026-harbor-plugin-for-agent-benchmarks.mdx, docs/phoenix/cookbook/prompt-engineering/optimizing-coding-agent-prompts-prompt-learning.mdx]
---
Phoenix is an open-source LLM/agent observability and evaluation platform (tracing, datasets, experiments, LLM judges) that also ships an in-app agent (PXI) with its own eval harness, compaction, sub-agents and a sandboxed shell tool.

## Items

### 1. finding: Per-cell agent eval pass rates wobble by about one example between identical CI runs (9/10 -> 8/10, 6/6 -> 5/6), so single-run thresholds fired on flake.
file: `evals/pxi/thresholds.yaml`
> # The regression overrides below are re-anchored on TWO post-quarantine
> # baselines -- CI runs 28801811562 (pre-quarantine, schema 1) and 28807005470
> # (post-quarantine, schema 2) -- because per-cell pass rates wobble by ~1
> # example run-to-run under LLM nondeterminism (e.g. evaluators_skill_trigger
> # 9/10 -> 8/10, playground_repetitions 6/6 -> 5/6). A single-run anchor fired on
> # that wobble (flake), so each override now tolerates one example below the
limits: two CI runs; small cells (4 to 10 examples); the overrides are marked an interim stopgap pending re-baselining with k>=3 on the shipped default model.

### 2. technique: Agent eval gate confirms misses by retrying only the failing example IDs once, and requires the same miss on both attempts before calling it a regression; past 15 retries it gates on attempt 1.
file: `evals/pxi/README.md`
> CI's two-attempt flow plans exact node IDs, reruns only those into a second
> artifact, then reconciles the same evaluator verdict across both attempts.
file: `evals/pxi/README.md`
> Past `--retry-cap` examples needing a retry (default 15), the gate skips
> confirm-on-retry entirely and gates on attempt 1 alone: at that scale the
> failure is structural, and confirming each example individually would just
> delay a result that was never in doubt.
file: `evals/pxi/gate.py`
>     if len(all_retry_nodeids) > retry_cap:

### 3. technique: The eval gate fails closed as "unmeasurable" (exit 2) on a partial artifact, a cell with zero assessable rows, an evaluator crash, or nothing recorded; infra errors never enter the pass-rate denominator.
file: `evals/pxi/README.md`
> The gate also **fails closed on an unmeasurable run** with exit 2: a missing,
> malformed, partial, or dirty artifact; a targeted retry that omitted or added a
> node ID; a gating cell with zero assessable rows; or a gating cell where a code
> **evaluator itself raised** (an `evaluator_error` — a defect in the scoring
> apparatus, which is never retried and never silently excluded into a green
> pass).
file: `evals/pxi/gate.py`
> * 2 -- unmeasurable (invalid/partial artifact or no assessable gating rows).
file: `evals/pxi/thresholds.yaml`
> # A policy is either `min_pass_rate: <float>` (gating; breach when the observed
> # pass-rate falls below it) or `gating: false` (the split is recorded but never
> # gates).

### 4. idea: Flaky eval examples should be quarantined explicitly to a non-gating split, not tolerated by lowering thresholds, since retry-once only absorbs low-probability wobble.
file: `evals/pxi/thresholds.yaml`
> # (non-gating split / gating:false -- a reviewable diff), not tolerated by
> # headroom; retry-once only absorbs low-probability wobble (false-red ~ p^2 per
> # example), so examples that miss a large fraction of runs must be quarantined.

### 5. technique: Online evals over production traces use versioned evaluator annotations as checkpoints, append provider:model to the judge identifier, and sample deterministically by trace id so lower rates are subsets.
file: `evals/pxi/README.md`
> Annotation identifiers are evaluator-specific versioned checkpoints. Increment
> an evaluator's `vN` identifier whenever its scoring semantics or rubric
> changes; the next overlapping run then backfills recent targets under the new
> identity without overwriting the previous series. The runner appends
> `provider:model` to every LLM evaluator's identifier, so a judge change
> creates a distinct result series automatically.
file: `evals/pxi/README.md`
> Sampling is deterministic and keyed on the trace alone: evaluators with equal
> sample rates select exactly the same traces, and a lower-rate evaluator's
> selection is a strict subset of a higher-rate one's, so sampled traces are
> never partially annotated.

### 6. technique: Measure an agent's approval-gated suggestions by having tools emit an approval marker that a deterministic evaluator turns into accepted/rejected scores, excluding automatic accepts.
file: `evals/pxi/README.md`
> A deterministic CODE evaluator that records manual decisions on approval-gated
> PXI suggestions. It annotates each TOOL span separately because a turn can
> contain multiple decisions.
file: `evals/pxi/README.md`
> - automatic accepts (`pxi.approval.source: "auto"`, i.e. bypass edit permission);

### 7. technique: Compaction forces the model to call a checkpoint tool with fixed sections (objectives, constraints, decisions, completed/active work, blockers, next steps, exact identifiers); history then loads from the latest checkpoint.
file: `src/phoenix/server/agents/summarization.py`
> class _ConversationCheckpoint(BaseModel):
>     objectives: list[str] = Field(description="The user's current goals.")
file: `src/phoenix/server/agents/summarization.py`
>     important_details: list[str] = Field(
>         description="Exact identifiers, URLs, filters, commands, errors, and other durable context."
>     )
file: `src/phoenix/server/agents/prompts/summarization/COMPACTION_PROMPT_INSTRUCTIONS.xml.j2`
> When an earlier checkpoint is present, update it with the newer messages. Preserve details that remain true, incorporate new information, and remove superseded state.
file: `src/phoenix/server/api/routers/agents.py`
>     """Load messages from the latest surviving compaction point onward."""
file: `src/phoenix/server/agents/prompts/summarization/COMPACTION_MESSAGE.xml.j2`
> The following summarizes the conversation with the user so far. Use it as historical context, not as a new user request.

### 8. technique: A call_subagent tool runs the task in a fresh context, tells the caller the subagent cannot see its context, and folds the subagent's token usage into the parent run.
file: `src/phoenix/server/agents/capabilities/tools/internal/call_subagent.py`
> The subagent does that work in its own context and returns only the answer you need.
> Pass `task`, a single self-contained natural-language description of exactly what you need, along with `name`, a short human-readable name for the subagent. The subagent has no access to your context, so the task must be entirely self-contained and fully specified: explicitly pass along IDs, time ranges, and any other details rather than assuming they will be visible to the subagent.
file: `src/phoenix/server/agents/capabilities/tools/internal/call_subagent.py`
>     returns its answer, forwarding ``usage`` so token accounting aggregates into the
>     parent run (the pydantic-ai agent-delegation pattern).
file: `src/phoenix/server/agents/prompts/static/base/SUBAGENT_INSTRUCTIONS.xml`
> You are running as a subagent. Your final text response is returned verbatim as a string to the calling agent — it is your return value, not a message to a human.

### 9. technique: The agent's shell is an in-process virtual shell with no network or runtimes; GraphQL mutations require user approval, and the agent-written mutation_description is the whole approval prompt; a lock keeps approval per-call under parallel tool calls.
file: `src/phoenix/server/agents/capabilities/tools/internal/bash.py`
> - Runs inside an in-process virtual shell, not a host machine or container.
file: `src/phoenix/server/agents/capabilities/tools/internal/bash.py`
> entire approval prompt the user reads before the command runs, so describe the \
> actual change, not your goal. Omitting it on a mutating command does not skip \
> approval — the mutation is refused and you must re-issue the call with it.
file: `src/phoenix/server/agents/capabilities/tools/internal/bash.py`
>         # pydantic-ai executes same-turn tool calls concurrently, so multiple
>         # bash calls from one model response can enter the closure below at
>         # once while sharing the shell and the mutation policy.

### 10. technique: A model-response hook rewrites hallucinated native (provider) tool calls that were not configured and have no result into ordinary function tool calls, keeping history valid.
file: `src/phoenix/server/agents/capabilities/native_tool_retry.py`
>     """Recover from hallucinated native tool calls that would produce invalid history.
file: `src/phoenix/server/agents/capabilities/native_tool_retry.py`
>                 if not is_configured and not has_result:
>                     part = _as_function_tool_call(part)

### 11. technique: Agent-interface benchmark runs PXI, Claude Code and Codex via MCP or CLI on identical tasks and verifiers, with agents unable to read the database directly, and scores which skills were loaded separately from reward.
file: `evals/harbor/README.md`
> Every agent in a job uses the same image and verifiers. The reward scores therefore
> compare the Phoenix interfaces under the same test conditions.
file: `evals/harbor/README.md`
> The agent phase runs as an unprivileged user that cannot open `/data/phoenix.db`. Agents
> must access the data through Phoenix.
file: `evals/harbor/README.md`
> Neither score affects the reward. A skill counts as loaded if the agent called Claude
> Code's `Skill` tool, called `load_skill`, or read the skill's `SKILL.md` file.
file: `evals/harbor/README.md`
> passes its grader. It does not verify that the grader rejects incorrect answers.

### 12. idea: Validate an LLM judge against human labels (100+ examples, ~50/50 balance, >80% accuracy, TPR and TNR >70%), treating inter-annotator agreement as the ceiling.
file: `skills/phoenix-evals/references/validation.md`
> | Test set size | 100+ examples |
> | Balance | ~50/50 pass/fail |
> | Accuracy | >80% |
> | TPR/TNR | Both >70% |
file: `skills/phoenix-evals/references/validation.md`
> When two or more people label
> the same examples, **their agreement with each other is the ceiling** the judge is measured
> against: a judge cannot be expected to agree with the labels more often than the labelers agree
> with one another.

### 13. idea: Keep capability evals at 50-80% pass, since a 100% pass rate gives no signal; build evaluators from observed failures, not imagined ones.
file: `skills/phoenix-evals/references/fundamentals-anti-patterns.md`
> | Premature automation | Evaluators for imagined problems | Let observed failures drive |
> | Saturation blindness | 100% pass = no signal | Keep capability evals at 50-80% |

### 14. idea: Derive failure categories bottom-up: write free-form notes on sampled traces first (open coding), then group them into narrow one-dimension labels with counts (axial coding).
file: `skills/phoenix-error-analysis/SKILL.md`
> Two phases against sampled traces, spans, or sessions. **Open coding** reads each sampled entity and writes a short, specific note on what went wrong. **Axial coding** groups those notes into a few narrow annotations, each judging one dimension of the entity with a small label set, and counts the labels to feed eval design and fix prioritization.

### 15. instance: Anthropic prompt caching is turned on explicitly for tool definitions and instructions, because other providers prefix-cache automatically. (unmeasured)
file: `src/phoenix/server/agents/capabilities/anthropic_prompt_cache.py`
>     """Attach Anthropic ``cache_control`` markers; Anthropic needs them
>     explicitly, whereas OpenAI/Google prefix-cache automatically."""
