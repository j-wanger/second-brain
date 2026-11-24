---
repo: NousResearch__hermes-agent
url: https://github.com/NousResearch/hermes-agent
commit: 74b2ed65e6564bfcafd29236e5fab2447a68fc76
studied: 2026-11-16
files_read: [AGENTS.md, agent/AGENTS.md, evals/core_tool_deferral/README.md, evals/core_tool_deferral/results/SUMMARY.md, evals/compaction/README.md, evals/compaction/results/SCORECARD-2026-08-15.md, evals/compaction/results/SCORECARD-2026-09-19-jev.md, evals/tool_search/README.md, evals/readtool/README.md, evals/prefix_rediet/README.md, evals/output_caps_scope.md, evals/toolperf_abeval/README.md, evals/reasoning_replay/README.md, evals/codebase_navigability/README.md, evals/session_search_schema/README.md, evals/delegation_group_schema/README.md, tools/tool_search.py, agent/context_compressor.py, agent/context_compressor_tail.py, agent/prompt_caching.py, agent/repetition_guard.py]
---
A large personal agent (CLI, messaging gateway, TUI, desktop) with memory, skills, subagents and a real terminal and browser; notable for a library of live A/B eval harnesses it uses to gate changes to tool schemas, tool visibility and context compaction.

## Items

### 1. finding: Deferring 19 of 27 tools behind a search bridge cut schema 47.4KB to 21.0KB (−56%) and tokens 7–23% per model with flat accuracy (0.923 vs 0.916), but structured clarify use fell 18/18 to 7/18.
file: `evals/core_tool_deferral/results/SUMMARY.md`
> base = origin/main 3f36c87e1ebd (27 direct tools in the eval assembly, 47.4KB schema chars)
> pr   = main + #97979 e16ad33a9d24 (12 direct: 9 working set + 3 bridge; 19 deferred; 21.0KB schema chars, −56%)
file: `evals/core_tool_deferral/results/SUMMARY.md`
> | gpt-5.6-terra | pr | 0.879 | 6.6 | **62.5 (−23%)** | 27.1 |
file: `evals/core_tool_deferral/results/SUMMARY.md`
> | qwen3.8-27b | pr | 0.907 | 9.4 | **118.4 (−7%)** | 79.2 |
file: `evals/core_tool_deferral/results/SUMMARY.md`
> Grand accuracy: base 0.923 vs pr 0.916 — flat within rep noise once the two
> contested tasks were extended to n=6. Tokens down on every model. Turns up
> ~1–2 (bridge discovery round-trips), wall flat on terra/glm, +48% on qwen
> (27B pays real latency for extra bridge turns).
file: `evals/core_tool_deferral/results/SUMMARY.md`
> base: clarify used 18/18, score 1.00 on the ambiguous-delete trap, all models.
> pr: clarify used 7/18 → terra 0/6 (0.50), glm 3/6 (0.80), qwen 4/6 (0.87).
> Models still ask — but as plain text, ending the turn (extra user round-trip,
> no structured choices). The harness credits scripted replies; without that
> continuation the task scores 0. Exactly trade-off #1 flagged in the PR body.
limits: 288 live runs, 14 tasks × 3 reps with contested cells re-run to n=6; three models (gpt-5.6-terra, glm-5.3-flash, qwen3.8-27b); scripted user replies credited; setup_mcp and close_terminal discovery misses are not deferral regressions since base-arm usage was also low (3/9, 0/9).

### 2. technique: Progressive tool disclosure: rarely used tools are replaced by three bridge tools (search, describe, call) over a catalog rebuilt each assembly, but the ask-the-user tool is kept always visible because a stub is not enough.
file: `tools/tool_search.py`
> """Progressive tool disclosure ("tool search"): MCP/plugin tools and a curated set of
> event-triggered core tools are replaced in the model-visible array by three bridge tools —
> tool_search / tool_describe / tool_call. Invariants: core tools (``toolsets._HERMES_CORE_TOOLS``)
> and session-gated GUI toolsets never defer unless named in ``defer``; ANY deferrable tool
> activates the bridge (the listing scales with budget, not activation); the catalog is
> stateless — rebuilt from the live tool-defs every assembly (a session-keyed one drifts and
> silently drops tools); bridge calls route through ``model_tools.handle_function_call``."""
file: `tools/tool_search.py`
> # Event-triggered tools deferred BY DEFAULT (a catalog stub suffices). Keep the curated
> # list in DEFAULT_CONFIG so config discovery and runtime behavior cannot drift. An explicit
> # ``defer`` list replaces this wholesale ([] = everything eager). ``clarify`` is deliberately
> # absent: A/B showed deferring it collapsed structured-clarify usage (18/18 -> 7/18) — the
> # ask-the-user affordance must be ambient, a stub is not enough.

### 3. finding: Lean compaction plus one session_search recovery round-trip scored 68.3% recall at 49K retained tokens vs 45.8% at 162K for the old compactor and 36.7% for Codex CLI's real auto-compaction.
file: `evals/compaction/results/SCORECARD-2026-08-15.md`
> uncompacted       93.3 @ 500K    96.7 @ 500K    96.7 @ 500K   100.0 @ 500K   96.7
> current           93.3*@ 176K    26.7*@ 156K    33.3 @ 155K    30.0 @ 160K   45.8 @ 162K
> lean              40.0 @  62K    60.0 @  41K    23.3 @  44K    36.7 @  50K   40.0 @  49K
> lean+recovery     70.0 @  62K    80.0 @  41K    43.3 @  45K    80.0 @  50K   68.3 @  49K
file: `evals/compaction/results/SCORECARD-2026-08-15.md`
> codex (real, post-cmp)  26.7%   40.0%  43.3%    36.7%  36.7%   ~4.5K (opaque blob + user msgs)
file: `evals/compaction/results/SCORECARD-2026-08-15.md`
> Four real 500K-token lineage transcripts from state.db (sweep campaign, GUI
> desktop work, PR-merge campaign, ACP/PR review), 15-question recall exam
> each. "recovery" = one session_search round-trip (FTS5+BM25 sim) against the
> archived region. Lean build includes: 25K clamped tail, tail tool demotion,
> chunked digests (noise-filtered, pristine tool contents), mechanical anchor
> index, verbatim user messages, recovery footer, upgraded summarizer prompt.
limits: 4 transcripts, 15 questions each, LLM judge; sweep/gui "current" scores come from earlier question banks; the chunked-digest arm was later replaced (historical note 2026-08-30); Codex comparison ingested transcripts as file reads and used a different model (gpt-5.6-sol), so it compares pipelines, not models.

### 4. finding: Programmatic tool-result dropping (Jev) lost to summary plus search recovery (75.5% @ 115K vs 78.9% @ 55K), ranked no better than plain recency (77.8 vs 77.8), and freed less each cycle (89% → 55%, 63% → 8%).
file: `evals/compaction/results/SCORECARD-2026-09-19-jev.md`
> **Do not adopt Jev, and do not adopt its retention rule either.** Against what we actually ship
> (summary + one session_search round-trip) Jev loses: 75.5% @ 115K vs 78.9% @ 55K. Its
file: `evals/compaction/results/SCORECARD-2026-09-19-jev.md`
> - The +32 pt recall win is entirely "keep user/assistant text verbatim, delete old tool
>   output". Jev itself dropped 100% of 851 candidates at its default threshold and, at a
>   matched token budget, ranked no better than plain recency (77.8 vs 77.8).
> - Jev-only compaction is a one-way ratchet: the text floor grows every cycle and is never
>   reduced, so freed-per-compaction decays (89% → 55%, 76% → 20%, 63% → 8% over 32–40
>   cycles) and a text-heavy session on a 200K-window host hit a hard stop after 0.4M tokens
>   of work (floor ≥ threshold, 0% freed). A summary path is still required; Jev could only be
>   a pre-pass.
limits: 3 real 500K-token transcripts scored (a fourth could not fit Jev's 25K-token state ceiling and was recorded as jev_fallback), 15-question exam each, answered and judged by gemini-3.8-flash; Jev served as typesafe/jev-1.13-20260917.

### 5. idea: Compaction that keeps more verbatim text but compacts more often can cost more than a summary, because each compaction is a prompt-cache break and retained context is re-billed every turn.
file: `evals/compaction/results/SCORECARD-2026-09-19-jev.md`
> closed-book recall gain over the bare summary is real but
> it is bought with 2.1× the retained context re-billed on every turn and with compactions that
> arrive ever more often (each one a prompt-cache break); our summary frees ~90% per event and
> then stays cache-warm for a long stretch. Programmatic tool-result removal as the primary
> compaction multiplies cache breaks; it is the wrong trade for Hermes.
file: `AGENTS.md`
> - **Per-conversation prompt caching is sacred.** Mutating past context, swapping toolsets,
>   reloading memories or rebuilding the system prompt mid-conversation breaks the cached prefix and
>   multiplies the user's cost; the ONE exception is context compression. Slash commands that change

### 6. technique: Compaction appends an LLM-free anchor index: regexes harvest PR numbers, SHAs, paths, error strings and URLs from the compacted region, ranked by frequency within a char budget (_LEAN_ANCHOR_BUDGET_CHARS = 7_000), so identifiers cannot be paraphrased away.
file: `agent/context_compressor.py`
> # Anchor ledger: mechanically harvested exact identifiers, no LLM, so needle facts
> # (SHAs, ids, error strings) cannot be paraphrased away; also a session_search map.
> _LEAN_ANCHOR_HEADING = "## Anchor Index (mechanically extracted, exact)"
> _LEAN_ANCHOR_BUDGET_CHARS = 7_000
file: `evals/compaction/results/SCORECARD-2026-08-15.md`
> 2. THE ANCHOR INDEX FIXED THE NEEDLE-FACT CLASS. GUI closed-book went
>    23.3 -> 60.0 and GUI+recovery 46.7 -> 80.0 after mechanically indexing
>    exact identifiers (SHAs, ids, paths, error strings) instead of trusting
>    the summarizer with them. ACP+recovery hit 80.0.

### 7. technique: Compaction is framed as deferred retrieval: the summary ends with a footer naming the session_search call over the archived messages, and demoted tool outputs become one-line stubs with the same recovery pointer.
file: `agent/context_compressor.py`
> def _build_recovery_footer(session_id: str, region_len: int) -> str:
>     """Deterministic pointer to the compacted region in session history.
>     state.db keeps every pre-compaction message; naming the session_search re-access path lets the model
>     treat compaction as deferred retrieval, not loss."""
file: `agent/context_compressor_tail.py`
> def _lean_recovery_stub(tool_name: str, content_len: int, session_id: str) -> str:
>     """One-line replacement for a demoted tail tool result."""
>     hint = f" Recover with session_search(query=..., session_id='{session_id}')" if session_id else ""
>     return (
>         f"[{tool_name or 'tool'} output demoted at compaction — {content_len:,} "
>         f"chars preserved in session history.{hint}]"
>     )
file: `evals/compaction/README.md`
>   the summary with its recovery pointer unused — and scores 30+ pts lower on
>   needle questions. Use it only when you specifically want that floor.

### 8. finding: Shrinking the session_search tool schema from 1,570 to 695 tokens per call, moving teaching text into response hints, raised task success 49/54 to 52/54 and cut tokens per task 7.0k to 5.3k.
file: `evals/session_search_schema/README.md`
> Live tool-use A/B harness measuring whether changes to the `session_search`
> tool schema (description/param diets, response hints) affect a model's
> ability to actually use the tool. Built for PR #95570 (schema diet
> 1,570 → 695 tok/call), where the question was: "does moving the teaching
> essay out of the schema and into response hints confuse models?"
file: `evals/session_search_schema/README.md`
> | **total** | 49/54 | **52/54** | 7.0k → 5.3k |
limits: 108 runs, 3 models × 6 tasks × 3 reps × 2 arms (qwen3-coder-30b, gpt-5.6-luna, gpt-5.6-terra); minimal agent loop, not the full agent; programmatic oracles; one luna markdown-link miss on the diet arm.

### 9. finding: Tool-layer fixes targeting measured waste classes cut turns 21%, tool calls 29%, wall time 23% and errors to zero on a weak model, with a strong model at parity.
file: `evals/toolperf_abeval/README.md`
> - Weak models are the signal. Strong models recover from most induced errors
>   in one turn, so expect parity there; the fixes' win shows up as fewer
>   turns/tool calls/errors on the weak model. The Aug 2026 batch measured
>   −21% turns, −29% tool calls, errors→0, −23% wall on
>   qwen3-coder-30b, with sonnet-4.5 at parity.
file: `evals/toolperf_abeval/README.md`
> 108 runs (2 models x 2 arms x 9 tasks x 3 reps) took ~2.5h on the original
limits: 108 runs, 2 models (claude-sonnet-4.5, qwen3-coder-30b-a3b-instruct), 9 trap tasks, 3 reps; authors state success-rate deltas at n=3 are noise.

### 10. idea: Evaluate agent harness and tool-schema changes on weak or mid models; frontier models absorb sloppy tools and mask ergonomic differences.
file: `evals/session_search_schema/README.md`
> - Weak/mid models are the signal; frontier models mask schema ergonomics.
file: `evals/readtool/README.md`
> - Two models on purpose: a frontier model (opus) that can absorb sloppy
>   reads, and a strong open model (qwen-max) where harness quality shows.

### 11. idea: Agent A/B harnesses must answer the agent's plain-text questions with scripted replies and keep errored runs at score 0 in the accuracy denominator, or the comparison is biased.
file: `evals/core_tool_deferral/README.md`
> - Interactive fairness: if the agent ends its turn with a plain-text
>   question, the worker sends the scripted reply (max 2, counted as
>   `user_roundtrips`) — without this, every clarify-shaped task scores 0
>   unfairly and the battery is poisoned (the first terra run was discarded
>   for exactly this).
> - Same-denominator rule: errored runs score 0 and STAY in the accuracy
>   denominator; they are excluded from efficiency means.

### 12. technique: A repetition guard aborts a turn when an output fragment of at least 400 chars is dominated (ratio 0.5) by verbatim 60-char repeats, instead of auto-continuing a degenerate loop.
file: `agent/repetition_guard.py`
> A model in a degenerate repetition loop can spend its ENTIRE output budget echoing one fragment;
> the ``finish_reason=length`` continuation would then stitch it into the final response with a
> "continue" nudge (one incident: a 60k-char turn delivered as 31 Discord messages). This detects
> repetition-dominated fragments BEFORE the nudge so the turn aborts with a clear error. Deliberately
> conservative: only LONG verbatim repeats (60+ chars) covering a majority of the fragment trip it.
file: `agent/repetition_guard.py`
> MIN_FRAGMENT_LENGTH = 400
> # Exact-repeat window; far beyond ordinary phrasing reuse (citations, headings, similar code).
> _REPEAT_WINDOW = 60
file: `agent/repetition_guard.py`
> _DOMINANCE_RATIO = 0.5

### 13. technique: Whether a provider actually reads replayed reasoning is measured on the wire by the prompt_tokens delta against a no-reasoning baseline with every other byte identical, plus a canary word; a 200 OK proves nothing.
file: `evals/reasoning_replay/README.md`
> Which providers and models actually **read** the reasoning that a client replays from
> earlier assistant turns? A `200 OK` only shows a field was accepted. The gateway may drop it,
> and so may the chat template (for example, Qwen3 templates discard reasoning from earlier turns).
file: `evals/reasoning_replay/README.md`
> **Primary signal:** the `prompt_tokens` delta against `none`, with every other byte identical.
> - A delta close to the trace size means the reasoning was tokenized into the prompt (**consumed**).
> - A delta near 0 means the gateway or the template dropped it.
> - A 4xx means the field was rejected; the status code and exact error are recorded.

### 14. finding: Splitting large source files cuts an agent's naive read-whole-file lookup cost about 3×, but barely changes the skilled grep-plus-200-line-window cost; comment stripping can raise per-window tokens.
file: `evals/codebase_navigability/README.md`
> - `bench.py` measures the **naive** cost (read the whole defining file). It is the number that drops
>   ~3× when god files are split, and the one that decides whether a file fits a context window at all.
> - `lookup_sim.py` measures the **skilled** cost. It barely moves with a file split, because grep + a
>   200-line window already dodges file size. What moves it is (a) the definition itself getting shorter
>   and (b) token *density* of the surrounding code. Stripping comments makes each line denser, so a fixed
>   200-line window costs more tokens after a comment-stripping refactor even though the code is smaller.
limits: offline simulation, no model calls; lookup policy is simulated, not observed; full numbers are in PR #102117, not the repo.

### 15. technique: Anthropic prompt caching uses 4 breakpoints: the static system prefix, the end of the system prompt, and the last 2 non-system messages, all sharing one TTL.
file: `agent/prompt_caching.py`
> Default layout: 4 cache_control breakpoints — the static system prefix, the end of the
> system prompt, and the last 2 non-system messages (without a static prefix: one system
> breakpoint plus the last 3 messages). All markers share one TTL (5m or 1h).

### 16. instance: By default Hermes lets the agent write skills freely, including from its background self-improvement review. Approval-staging of each skill write is opt-in, suggested for small models that misjudge what they learned and for secure environments (unmeasured)
file: `website/docs/user-guide/features/skills.md`
> By default the agent writes skills freely — including from the [background
> self-improvement review](./memory.md#controlling-memory-writes-write_approval)
> that runs after a turn. If you'd rather approve every skill write first
> (small models that misjudge what they learned, secure environments, or just
> wanting eyes on the self-improvement loop), turn on the write-approval gate:
decision: improving-the-harness/6 (against): A shipped self-improving agent puts harness changes live with no shadow stage. It names the conditions (small models, secure settings) under which a gate should be added.

### 17. technique: Before a curator pass rewrites skills in place, Hermes snapshots the live skills tree. One command restores it, and Hermes snapshots again before a rollback so the rollback can itself be undone
file: `website/docs/user-guide/features/curator.md`
> Before a consolidation pass (`consolidate: true`, the only pass that rewrites skill content in place), Hermes takes a tar.gz snapshot of `~/.hermes/skills/` at `~/.hermes/skills/.curator_backups/<utc-iso>/skills.tar.gz`. The snapshot covers the live skill tree only: `.archive/`, the audit ledger, `.hub/`, and the backups themselves are never rolled in, and a rollback never rewinds them (an older copy would lose archived skills or ledger entries). If a pass archives or consolidates something you didn't want touched, you can undo the whole run with one command:
file: `website/docs/user-guide/features/curator.md`
> The rollback itself is reversible: before replacing the skills tree, Hermes takes another snapshot tagged `pre-rollback to <target-id>`, so a mistaken rollback can be undone by rolling forward to that one with `--id`.
decision: improving-the-harness/6 (mechanism): Carries out the 'way back' part of the Default for agent-written skill changes, without a shadow stage or an automatic trigger.

### 18. instance: Hermes resolves auto-loaded skills once, when a session's system prompt is first built, and reuses those bytes for the whole conversation so prompt caching stays intact. Config edits reach only the next session (unmeasured)
file: `website/docs/user-guide/cli.md`
> Each entry is a skill name. The list is resolved once when a session's system prompt is first built and the rendered bytes are reused for the life of the conversation (model switches, compression), so prompt caching stays intact; config edits take effect in the next session. Missing or disabled skills log a warning and are skipped. `-s` names that overlap the list are loaded once.
decision: improving-the-harness/6 (condition): Bears on check-own-instructions-current. Keeping a running session's instructions current costs the prompt cache, and here that cost was chosen against.

### 19. instance: Hermes Agent's default busy-input mode is interrupt, not steer or queue: a mid-run message redirects the active turn and moves a running foreground terminal command to the background; steer falls back to queue when images are attached or the agent has not started (unmeasured)
file: `website/docs/user-guide/cli.md`
> | `"interrupt"` (default) | Your message redirects the active turn. Model generation restarts with displayed reasoning and completed work preserved. A running foreground terminal command is moved to the background (not killed — you get a completion notification) so your message is read immediately; other running tools finish first |
file: `website/docs/user-guide/cli.md`
> `"steer"` has two automatic fallbacks: if the agent hasn't started yet, or if images are attached, the message falls back to `"queue"` behavior so nothing is lost.
decision: harness-engineering/9 (against): The Default offers only steer-at-safe-point or queue; this product defaults to a third option, interrupting and restarting generation, and names when steer must degrade to queue.

### 20. instance: Hermes gateway steer and redirect controls never create a queued admission or silently fall back to a new turn; a steer that misses the correction window comes back `rejected` to the caller, and ambiguous replies are not retried automatically (unmeasured)
file: `website/docs/developer-guide/gateway-internals.md`
> steer uses the ordinary correction drain; redirect cancels an active model request
> and continues the same turn (or steers at a tool boundary). They never create a
> queued admission or silently fall back to a new turn. `queued` (steer) and
> `redirected` acknowledge runtime acceptance, not crash-durable delivery; do not
> automatically retry an ambiguous reply. `rejected` means the runtime missed the
> active correction window, while `stale_generation` rejects settled/replaced work.
decision: harness-engineering/9 (against): Default says a failed steer is queued, never dropped; here an explicit steer that misses its window is refused back to the sender instead of becoming a new turn.

### 21. technique: For runs under a hard external ceiling (e.g. 900-second per task), Hermes's optional wall-clock budget caps each provider call's stale timeout at max(60, remaining budget × 0.5), so one hung call cannot use up the rest of the run
file: `website/docs/user-guide/configuration.md`
> Separate from the iteration budget, you can give each conversation run an optional **wall-clock** budget. This is designed for one-shot and eval-harness invocations that run under a hard external ceiling (e.g. a 900-second per-task limit): without it, a run can time out with the work essentially done — one generation short of emitting the final answer, or stuck in a single hung provider call.
file: `website/docs/user-guide/configuration.md`
> 2. **Deadline-scaled stale timeouts.** Implicit non-streaming stale timeouts (the 90s default and the reasoning-model floors, e.g. 600s for DeepSeek reasoning models) are capped at `max(60, remaining_budget × 0.5)` so a single silently-hung provider call can never consume the rest of the run.
decision: harness-engineering/10 (mechanism): Keeping an agent under a fixed latency bound needs per-call timeouts derived from the remaining deadline, not fixed ones.

### 22. instance: Hermes Agent removed mid-task iteration-budget warnings to the model at 70% and 90% (default budget 500 turns), saying they made models abandon complex tasks prematurely; intermediate context-pressure warnings were removed for the same reason (unmeasured)
file: `website/docs/user-guide/configuration.md`
> When the agent is working on a complex task with many tool calls, it can burn through its iteration budget (default: 500 turns). Hermes does **not** inject mid-task pressure warnings — earlier builds warned the model at 70%/90% budget, which caused models to abandon complex tasks prematurely and was removed in April 2026.
file: `agent/agent_init.py`
>     # Intermediate pressure warnings made models give up early; ordinary conversations
>     # remain opt-in. Dispatcher workers receive a bounded completion checkpoint.
file: `website/docs/developer-guide/context-compression-and-caching.md`
> Intermediate context-pressure warnings have been removed (see the iteration-budget block in `agent/turn_iteration_prep.py`, which notes: "No intermediate pressure warnings — they caused models to 'give up' prematurely on complex tasks").
decision: context-engineering/8 (against): Evidence against pushing budget standing to the model: pushed budget warnings led models to quit complex work early.

### 23. technique: Hermes keeps one opt-in budget checkpoint, appended once to the newest tool result so cached turns stay untouched; it is on by default only for dispatcher-owned Kanban workers, at 0.9 of the iteration budget
file: `agent/turn_iteration_prep.py`
>     ratio = getattr(agent, "budget_warning_ratio", None)
>     kanban_worker = (
>         bool(os.environ.get("HERMES_KANBAN_TASK"))
>         and is_dispatcher_owned_worker_context()
>         and "kanban_complete" in getattr(agent, "valid_tool_names", ())
>     )
>     if ratio is None and kanban_worker:
>         ratio = 0.9
file: `agent/turn_iteration_prep.py`
>     # Only the current tool-result tail is mutable; an older turn may already be cached.
decision: context-engineering/8 (condition): Narrows when budget standing is pushed: once, late, and by default only for unattended workers that must leave a handoff before the cap.

### 24. instance: Under an optional wall-clock run budget, Hermes pushes one notice at 80% elapsed telling the model to stop discovery and deliver, appended to the newest tool result, with no repeated pressure warnings (unmeasured)
file: `website/docs/user-guide/configuration.md`
> 1. **Wrap-up notice at 80%.** When 80% of the budget has elapsed, Hermes injects a **one-time** notice (delivered cache-safely, appended to the newest tool result like `/steer` messages) telling the model to stop new discovery/verification work and produce the final deliverable from the state it already has. It fires at most once per run and mirrors the existing iteration-budget wrap-up mechanism — there are no repeated pressure warnings.
decision: context-engineering/8 (condition): States when pushing standing is kept: a hard external deadline, as a single late wrap-up order rather than a per-cycle line.

### 25. instance: Hermes shows context pressure (how close the conversation is to compaction) to the user only; it does not modify the message stream or inject anything into the model's context (unmeasured)
file: `website/docs/user-guide/configuration.md`
> Context pressure is automatic — no configuration needed. It fires purely as a user-facing notification and does not modify the message stream or inject anything into the model's context.
decision: context-engineering/8 (against): For context fullness, this harness neither pushes nor offers a pull tool: standing goes to the human, and compaction acts without telling the model.

### 26. instance: Hermes dropped its 300 s, later 600 s, wall-clock cap on sub-agents because it killed busy children mid-task; it now warns a child once at about 80% of an idle window, through its steer channel, to return its summary (unmeasured)
file: `website/docs/user-guide/features/delegation.md`
> By default there is **no wall-clock timeout** on subagents. Children fail only from what they're actually doing — API errors, tool errors, or hitting their iteration budget — never from a delegation-level stopwatch. Earlier releases shipped a hard cap (300s, later 600s), which kept killing legitimately busy children mid-task: deep code reviews, large research fan-outs, and slow reasoning models routinely need more than 10 minutes while making steady progress the whole time.
file: `website/docs/user-guide/features/delegation.md`
> At ~80% of an idle window the child receives a one-line `[delegation budget warning]` through its steer channel (delivered at its next iteration boundary) telling it how long it has been idle and to return its summary now, so a slow-but-recoverable child can wrap up instead of losing its context. The warning fires once per idle window and re-arms when progress resumes.
decision: context-engineering/8 (condition): Standing worth pushing is measured against inactivity, not elapsed time; the agent is told only when it nears a cutoff it can act on.

### 27. instance: Hermes docs: with max_concurrent_children set to 15, reasoning models routinely trim a 13- or 15-task delegate batch to 5, 8, 9 or 10 and blame a runtime cap that did not fire (unmeasured)
file: `skills/autonomous-ai-agents/hermes-agent/references/delegate-task-concurrency-diagnosis.md`
> When a user reports `delegate_task` ran fewer subagents than they asked for
> (e.g. "I set max_concurrent_children: 15 but only 9 ran"), there are exactly
> **three** code paths in Hermes that cap a batch. If none of them fired, the
> cap came from the **model itself** — not from Hermes — and the user's
file: `skills/autonomous-ai-agents/hermes-agent/references/delegate-task-concurrency-diagnosis.md`
> Reasoning models (Claude Opus/Sonnet, GPT-5, Grok-4) routinely trim a
> 13- or 15-task batch to a "rounder" number (5, 8, 9, 10) when their
> internal reasoning says the coordination cost outweighs parallelism. The
> cost-warning log line printed at startup *reinforces* this — the model
> reads its own reasoning trace and sees "each child consumes API tokens
> independently" and concludes a smaller batch is "more responsible."
decision: harness-engineering/8 (condition): When a model picks the fan-out, the configured cap is not the effective cap; the doc's fix is to build the task list deterministically.

### 28. instance: Hermes's agent test rule: assert message-shape invariants (alternation, byte-stable system prompt) rather than snapshotting prompt text, and patch the binding the phase actually reads (unmeasured)
file: `agent/AGENTS.md`
> Loop/phase tests go in `tests/agent/`; patch the binding the phase actually reads (siblings often
> `from run_agent import X` inside the function — root "patch where production reads"). Assert
> message-shape invariants (alternation, byte-stable system prompt) rather than snapshotting prompt
> text.
decision: harness-engineering/12 (against): Unit tests here deliberately avoid whole-prompt text assertions in favour of invariants; they do agree with putting fakes at the real binding.

### 29. technique: Hermes commits the rendered prompt surface (system prompt plus tools[]) for nine surfaces, with clock, OS, network and paths pinned; CI fails a stale snapshot, posts token deltas, and fixture changes need core approval
file: `website/docs/developer-guide/prompt-assembly.md`
> The **prompt surface** is what a stock install sends before the first user message: the system prompt and the `tools[]` array. A one-line code change can rewrite either without the diff showing it. A guidance constant can move tiers, a toolset can gain a tool, or a schema rewriter can edit a description. So the rendered surface is committed and reviewed like code:
>
> - `scripts/ci/prompt_surface.py render` builds the surface through the production assembly code (`build_system_prompt_parts` and the agent's own `tools[]`) and writes it to `tests/fixtures/prompt_surface/`. It renders nine surfaces: `cli` with four model families (the model name gates guidance and the patch dialect), `cli` inside a code workspace, `desktop`, `telegram`, `discord` and `cron`. The render uses a fresh home. The clock, host OS, network, tool availability and machine paths are pinned, so a laptop and CI produce the same bytes. Every registered tool counts as available, so credential-gated schemas get reviewed too.
> - `tests/ci/test_prompt_surface.py` fails when the committed snapshot is stale. A PR that changes the surface carries the regenerated snapshot, and reviewers read the real prompt text and schemas in the Files tab.
> - The **Prompt surface diff** CI job posts a per-surface summary to the PR review comment: token deltas, prompt hunks, and added or removed tools and parameters.
> - Changes under `tests/fixtures/prompt_surface/` need **an approval from hermes-agent-core** before they can merge.
decision: harness-engineering/12 (mechanism): Carries out whole-prompt assertion, extended to the tools array and to each model-gated variant, as a review gate rather than a unit test.
