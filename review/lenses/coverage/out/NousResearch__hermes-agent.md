---
repo: NousResearch__hermes-agent
lens: coverage
---
## Items

### instance: By default Hermes lets the agent write skills freely, including from its background self-improvement review. Approval-staging of each skill write is opt-in, suggested for small models that misjudge what they learned and for secure environments (unmeasured)
file: `website/docs/user-guide/features/skills.md`
> By default the agent writes skills freely — including from the [background
> self-improvement review](./memory.md#controlling-memory-writes-write_approval)
> that runs after a turn. If you'd rather approve every skill write first
> (small models that misjudge what they learned, secure environments, or just
> wanting eyes on the self-improvement loop), turn on the write-approval gate:
decision: improving-the-harness/6 (against): A shipped self-improving agent puts harness changes live with no shadow stage. It names the conditions (small models, secure settings) under which a gate should be added.

### technique: Before a curator pass rewrites skills in place, Hermes snapshots the live skills tree. One command restores it, and Hermes snapshots again before a rollback so the rollback can itself be undone
file: `website/docs/user-guide/features/curator.md`
> Before a consolidation pass (`consolidate: true`, the only pass that rewrites skill content in place), Hermes takes a tar.gz snapshot of `~/.hermes/skills/` at `~/.hermes/skills/.curator_backups/<utc-iso>/skills.tar.gz`. The snapshot covers the live skill tree only: `.archive/`, the audit ledger, `.hub/`, and the backups themselves are never rolled in, and a rollback never rewinds them (an older copy would lose archived skills or ledger entries). If a pass archives or consolidates something you didn't want touched, you can undo the whole run with one command:
file: `website/docs/user-guide/features/curator.md`
> The rollback itself is reversible: before replacing the skills tree, Hermes takes another snapshot tagged `pre-rollback to <target-id>`, so a mistaken rollback can be undone by rolling forward to that one with `--id`.
decision: improving-the-harness/6 (mechanism): Carries out the 'way back' part of the Default for agent-written skill changes, without a shadow stage or an automatic trigger.

### instance: Hermes resolves auto-loaded skills once, when a session's system prompt is first built, and reuses those bytes for the whole conversation so prompt caching stays intact. Config edits reach only the next session (unmeasured)
file: `website/docs/user-guide/cli.md`
> Each entry is a skill name. The list is resolved once when a session's system prompt is first built and the rendered bytes are reused for the life of the conversation (model switches, compression), so prompt caching stays intact; config edits take effect in the next session. Missing or disabled skills log a warning and are skipped. `-s` names that overlap the list are loaded once.
decision: improving-the-harness/6 (condition): Bears on check-own-instructions-current. Keeping a running session's instructions current costs the prompt cache, and here that cost was chosen against.

### instance: Hermes Agent's default busy-input mode is interrupt, not steer or queue: a mid-run message redirects the active turn and moves a running foreground terminal command to the background; steer falls back to queue when images are attached or the agent has not started (unmeasured)
file: `website/docs/user-guide/cli.md`
> | `"interrupt"` (default) | Your message redirects the active turn. Model generation restarts with displayed reasoning and completed work preserved. A running foreground terminal command is moved to the background (not killed — you get a completion notification) so your message is read immediately; other running tools finish first |
file: `website/docs/user-guide/cli.md`
> `"steer"` has two automatic fallbacks: if the agent hasn't started yet, or if images are attached, the message falls back to `"queue"` behavior so nothing is lost.
decision: harness-engineering/9 (against): The Default offers only steer-at-safe-point or queue; this product defaults to a third option, interrupting and restarting generation, and names when steer must degrade to queue.

### instance: Hermes gateway steer and redirect controls never create a queued admission or silently fall back to a new turn; a steer that misses the correction window comes back `rejected` to the caller, and ambiguous replies are not retried automatically (unmeasured)
file: `website/docs/developer-guide/gateway-internals.md`
> steer uses the ordinary correction drain; redirect cancels an active model request
> and continues the same turn (or steers at a tool boundary). They never create a
> queued admission or silently fall back to a new turn. `queued` (steer) and
> `redirected` acknowledge runtime acceptance, not crash-durable delivery; do not
> automatically retry an ambiguous reply. `rejected` means the runtime missed the
> active correction window, while `stale_generation` rejects settled/replaced work.
decision: harness-engineering/9 (against): Default says a failed steer is queued, never dropped; here an explicit steer that misses its window is refused back to the sender instead of becoming a new turn.

### technique: For runs under a hard external ceiling (e.g. 900-second per task), Hermes's optional wall-clock budget caps each provider call's stale timeout at max(60, remaining budget × 0.5), so one hung call cannot use up the rest of the run
file: `website/docs/user-guide/configuration.md`
> Separate from the iteration budget, you can give each conversation run an optional **wall-clock** budget. This is designed for one-shot and eval-harness invocations that run under a hard external ceiling (e.g. a 900-second per-task limit): without it, a run can time out with the work essentially done — one generation short of emitting the final answer, or stuck in a single hung provider call.
file: `website/docs/user-guide/configuration.md`
> 2. **Deadline-scaled stale timeouts.** Implicit non-streaming stale timeouts (the 90s default and the reasoning-model floors, e.g. 600s for DeepSeek reasoning models) are capped at `max(60, remaining_budget × 0.5)` so a single silently-hung provider call can never consume the rest of the run.
decision: harness-engineering/10 (mechanism): Keeping an agent under a fixed latency bound needs per-call timeouts derived from the remaining deadline, not fixed ones.

### instance: Hermes Agent removed mid-task iteration-budget warnings to the model at 70% and 90% (default budget 500 turns), saying they made models abandon complex tasks prematurely; intermediate context-pressure warnings were removed for the same reason (unmeasured)
file: `website/docs/user-guide/configuration.md`
> When the agent is working on a complex task with many tool calls, it can burn through its iteration budget (default: 500 turns). Hermes does **not** inject mid-task pressure warnings — earlier builds warned the model at 70%/90% budget, which caused models to abandon complex tasks prematurely and was removed in April 2026.
file: `agent/agent_init.py`
>     # Intermediate pressure warnings made models give up early; ordinary conversations
>     # remain opt-in. Dispatcher workers receive a bounded completion checkpoint.
file: `website/docs/developer-guide/context-compression-and-caching.md`
> Intermediate context-pressure warnings have been removed (see the iteration-budget block in `agent/turn_iteration_prep.py`, which notes: "No intermediate pressure warnings — they caused models to 'give up' prematurely on complex tasks").
decision: context-engineering/8 (against): Evidence against pushing budget standing to the model: pushed budget warnings led models to quit complex work early.

### technique: Hermes keeps one opt-in budget checkpoint, appended once to the newest tool result so cached turns stay untouched; it is on by default only for dispatcher-owned Kanban workers, at 0.9 of the iteration budget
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

### instance: Under an optional wall-clock run budget, Hermes pushes one notice at 80% elapsed telling the model to stop discovery and deliver, appended to the newest tool result, with no repeated pressure warnings (unmeasured)
file: `website/docs/user-guide/configuration.md`
> 1. **Wrap-up notice at 80%.** When 80% of the budget has elapsed, Hermes injects a **one-time** notice (delivered cache-safely, appended to the newest tool result like `/steer` messages) telling the model to stop new discovery/verification work and produce the final deliverable from the state it already has. It fires at most once per run and mirrors the existing iteration-budget wrap-up mechanism — there are no repeated pressure warnings.
decision: context-engineering/8 (condition): States when pushing standing is kept: a hard external deadline, as a single late wrap-up order rather than a per-cycle line.

### instance: Hermes shows context pressure (how close the conversation is to compaction) to the user only; it does not modify the message stream or inject anything into the model's context (unmeasured)
file: `website/docs/user-guide/configuration.md`
> Context pressure is automatic — no configuration needed. It fires purely as a user-facing notification and does not modify the message stream or inject anything into the model's context.
decision: context-engineering/8 (against): For context fullness, this harness neither pushes nor offers a pull tool: standing goes to the human, and compaction acts without telling the model.

### instance: Hermes dropped its 300 s, later 600 s, wall-clock cap on sub-agents because it killed busy children mid-task; it now warns a child once at about 80% of an idle window, through its steer channel, to return its summary (unmeasured)
file: `website/docs/user-guide/features/delegation.md`
> By default there is **no wall-clock timeout** on subagents. Children fail only from what they're actually doing — API errors, tool errors, or hitting their iteration budget — never from a delegation-level stopwatch. Earlier releases shipped a hard cap (300s, later 600s), which kept killing legitimately busy children mid-task: deep code reviews, large research fan-outs, and slow reasoning models routinely need more than 10 minutes while making steady progress the whole time.
file: `website/docs/user-guide/features/delegation.md`
> At ~80% of an idle window the child receives a one-line `[delegation budget warning]` through its steer channel (delivered at its next iteration boundary) telling it how long it has been idle and to return its summary now, so a slow-but-recoverable child can wrap up instead of losing its context. The warning fires once per idle window and re-arms when progress resumes.
decision: context-engineering/8 (condition): Standing worth pushing is measured against inactivity, not elapsed time; the agent is told only when it nears a cutoff it can act on.

### instance: Hermes docs: with max_concurrent_children set to 15, reasoning models routinely trim a 13- or 15-task delegate batch to 5, 8, 9 or 10 and blame a runtime cap that did not fire (unmeasured)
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

### instance: Hermes's agent test rule: assert message-shape invariants (alternation, byte-stable system prompt) rather than snapshotting prompt text, and patch the binding the phase actually reads (unmeasured)
file: `agent/AGENTS.md`
> Loop/phase tests go in `tests/agent/`; patch the binding the phase actually reads (siblings often
> `from run_agent import X` inside the function — root "patch where production reads"). Assert
> message-shape invariants (alternation, byte-stable system prompt) rather than snapshotting prompt
> text.
decision: harness-engineering/12 (against): Unit tests here deliberately avoid whole-prompt text assertions in favour of invariants; they do agree with putting fakes at the real binding.

### technique: Hermes commits the rendered prompt surface (system prompt plus tools[]) for nine surfaces, with clock, OS, network and paths pinned; CI fails a stale snapshot, posts token deltas, and fixture changes need core approval
file: `website/docs/developer-guide/prompt-assembly.md`
> The **prompt surface** is what a stock install sends before the first user message: the system prompt and the `tools[]` array. A one-line code change can rewrite either without the diff showing it. A guidance constant can move tiers, a toolset can gain a tool, or a schema rewriter can edit a description. So the rendered surface is committed and reviewed like code:
>
> - `scripts/ci/prompt_surface.py render` builds the surface through the production assembly code (`build_system_prompt_parts` and the agent's own `tools[]`) and writes it to `tests/fixtures/prompt_surface/`. It renders nine surfaces: `cli` with four model families (the model name gates guidance and the patch dialect), `cli` inside a code workspace, `desktop`, `telegram`, `discord` and `cron`. The render uses a fresh home. The clock, host OS, network, tool availability and machine paths are pinned, so a laptop and CI produce the same bytes. Every registered tool counts as available, so credential-gated schemas get reviewed too.
> - `tests/ci/test_prompt_surface.py` fails when the committed snapshot is stale. A PR that changes the surface carries the regenerated snapshot, and reviewers read the real prompt text and schemas in the Files tab.
> - The **Prompt surface diff** CI job posts a per-surface summary to the PR review comment: token deltas, prompt hunks, and added or removed tools and parameters.
> - Changes under `tests/fixtures/prompt_surface/` need **an approval from hermes-agent-core** before they can merge.
decision: harness-engineering/12 (mechanism): Carries out whole-prompt assertion, extended to the tools array and to each model-gated variant, as a review gate rather than a unit test.
