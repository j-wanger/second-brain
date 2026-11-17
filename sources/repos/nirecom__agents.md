---
repo: nirecom__agents
url: https://github.com/nirecom/agents
commit: 49d055a8c2e060b47d8cc5fe99c11ea40830b8db
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, CLAUDE.md, settings.json, docs/architecture/concern-ledger.md, docs/architecture/rtk.md, docs/history.md, docs/history/2026.md, agents/outline-planner.md, bin/lib/concern-ledger/core.sh, bin/lib/concern-ledger/reduce.sh, hooks/workflow-gate.js, hooks/stop-premature-stop-guard.js, hooks/scan-inbound.js, hooks/block-subagent-sentinels.js, hooks/lib/decision-time-limit.js, hooks/workflow-gate/review-scope-delta.js, docs/architecture/jev.md, docs/architecture/jev/decision-record.md, hooks/lib/jev/registry.js, hooks/lib/jev/breaker.js, agents/supervisor.md, docs/architecture/claude-code/rules-injection.md, hooks/lib/rules-injection-policy.js, hooks/subagent-dispatch-prompt.js, skills/_shared/subagent-concurrency.md, skills/_shared/judge-decomposition.md, rules/prompt.md, skills/_shared/codex-review-loop.md, skills/_shared/codex-review-loop/upstream-inconsistency-pause.md, rules/core-principles.md, rules/mid-workflow-findings.md, docs/architecture/claude-code/state-handoff-record.md, docs/architecture/claude-code/progress-file.md, skills/resume-session/scripts/summarize-transcript-tail.md, docs/architecture/claude-code/supervisor-codex-input.md, rules/user-escalation.md, docs/architecture/cross-session-messaging.md, agents/complexity-judge.md, skills/_shared/judge-task-complexity.md, docs/scan-outbound.md, hooks/scan-outbound.js, hooks/workflow-state/complexity-routing.js]
---
A Claude Code (and Copilot) harness that encodes a development workflow (research, plan, tests, code, security review, docs, merge) as a hook-enforced per-session state machine, with Claude/Codex plan-review loops and a persistent concern ledger for multi-round reviews.

## Items

### 1. technique: Encode the agent's process as a state machine the model queries for its next step; a PreToolUse hook blocks `git commit` until every required step is complete or explicitly skipped with a reason.
file: `README.md`
> Most agent frameworks rely on the model to remember process steps. This framework encodes
> the dev workflow as a deterministic next-step-driven state machine. After each skill completes,
> the model queries `bin/workflow/next-step` for the next step; a PreToolUse hook physically
> blocks `git commit` until every required step completes or is explicitly skipped with a reason.
file: `hooks/workflow-gate.js`
> // Claude Code PreToolUse hook: enforce workflow step completion before git commit

### 2. technique: A Stop hook detects when the agent stops while the state machine still says ACTION=invoke, blocks the stop to auto-resume it, and keeps an exemption table for legitimate pauses (user dialog, awaiting approval, step in flight).
file: `hooks/stop-premature-stop-guard.js`
> // Stop hook: C4 premature-stop guard — detects ACTION=invoke being ignored and auto-resumes Claude.
> // Fires when Claude stops despite next-step returning ACTION=invoke (workflow step pending).
> // Records a warning/workflow finding and outputs decision:block to trigger auto-resume.
file: `hooks/stop-premature-stop-guard.js`
> { id: "step-in-flight",    phase: "session", test: (c, d) => !!d.anyStepInFlight(c.sid) },

### 3. technique: Step-completion markers are echo sentinels; the model may emit ordinary step marks, but the user-verification sentinel is an `ask` permission, and a hook blocks subagents from emitting any sentinel or advancing state.
file: `settings.json`
> "ask": [
>       "Bash(echo \"<<WORKFLOW_USER_VERIFIED: *>>\")",
file: `README.md`
> `ask` permission dialog is intentional: it ensures the model cannot mark a step done
> or override a gate without explicit user confirmation.
file: `hooks/block-subagent-sentinels.js`
> const BLOCK_MESSAGE =
>   "subagent cannot emit WORKFLOW sentinels — sentinels are reserved for the orchestrator (main conversation)";

### 4. idea: When tracking review findings across rounds, prefer identity rules whose failure is visible: a wrong merge of two concerns is silent and permanent, a missed merge is visible and cheap, so bind only on declared identity, never on similarity.
file: `docs/architecture/concern-ledger.md`
> The rejected alternatives were all forms of inference: same position in the list, same count of findings, similar wording above some threshold. Each fails in the same direction. A wrong bind is silent and permanent: it stamps one concern's history, severity, and round span onto different text, and no later round can detect that it happened. A missed bind is visible and cheap — the author sees one concern twice and says so.

### 5. technique: Concern ledger gives each reviewer finding a stable ID across rounds; a finding binds to an existing ID only if the reviewer names it or its frozen discriminator (8 hex of a hash over case-folded, token-sorted text) matches exactly.
file: `docs/architecture/concern-ledger.md`
> The ledger binds a report to an existing ID on exactly two grounds: the producer named the ID, or the concern's frozen discriminator — a hash of its case-folded, token-sorted text — matches exactly. Nothing else binds.
file: `bin/lib/concern-ledger/core.sh`
> # cl_discrim <text> — 8 hex over the case-folded, token-sorted text. Frozen at
> # first observation, so a reworded restatement deliberately does NOT match.

### 6. technique: A concern the reviewer stopped mentioning is marked resolved only if every producer's round was COMPLETE (min of self-reported execution and parser readability); otherwise it stays open and flagged stale, because absence may mean "not examined".
file: `docs/architecture/concern-ledger.md`
> So every staged round carries a three-valued completeness label (`COMPLETE` / `PARTIAL` / `ABSENT`), computed as the weaker of two independent signals: how the producer described its own execution, and how much of its report the parser could read. A producer that claims a clean sweep but emits an unreadable report is not complete.
file: `bin/lib/concern-ledger/reduce.sh`
> if [ "$blocked" -eq 1 ]; then flags="$(_cl_flag_add "$flags" "stale")"; fi
>         if [ "$amb" -eq 1 ]; then flags="$(_cl_flag_add "$flags" "ambiguous")"; blocked=1; fi
>         [ "$blocked" -eq 0 ] && CL_E_STATE[$id]="resolved"

### 7. finding: Under concurrent tool calls Claude Code cancelled slow PreToolUse hooks, silently dropping denies; worst ordinary decision was about 2.0 s but rose to about 8.7 s with 7 parallel sessions, so allow-deny hooks now ask after 10 s instead of being cancelled at 15 s.
file: `hooks/lib/decision-time-limit.js`
> // Below the 15 s settings.json timeout, above the worst measured ordinary decision.
> // Under load from 7 parallel sessions that rose to about 8.7 s (block-case-markers) and 8.0 s
> // (enforce-worktree), wall-clock durationMs from Claude Code transcripts, node start included.
> // 10 s leaves 5 s before the kill for node start, output and exit. That margin is estimated
file: `docs/history.md`
> Background: under concurrent tool calls Claude Code cancelled slow hooks at their `timeout`, so a deny silently vanished and an allow turned into a permission dialog.
file: `docs/history.md`
> first set to 8 s from the worst measured ordinary decision, about 2.0 s, times a safety factor of 4, then raised to 10 s after 8.7 s was observed across parallel sessions
limits: margin before kill is "estimated"; a check that can never fit (e.g. a 750-file commit scan) asks after 10 s; "The original dialog could not be reproduced on the final code"; single maintainer's machines.

### 8. technique: PostToolUse hook scans WebFetch results for prompt-injection signals with regexes, blocking high-confidence patterns (ChatML tags, "ignore previous instructions") and warning on role tags and long base64 blobs; fails open on parse errors.
file: `hooks/scan-inbound.js`
> // Claude Code PostToolUse hook: scan WebFetch results for prompt injection signals.
> //
> // BLOCK (high-confidence): chatml_tag, direct_override, direct_override_jp,
> //   disregard_jp, expose_system_jp, content_too_large
> // WARN (low-confidence): role_tag, base64_blob (60+ chars, benign-context excluded)
> // Fail-open on parse errors.

### 9. instance: Bash output is compressed by an external tool (RTK) via a PreToolUse rewrite to cut input tokens, but the harness's own workflow plumbing is always exempt so control signals reach the model at full fidelity. (unmeasured)
file: `docs/architecture/rtk.md`
> Agents repo internal commands are always excluded: any command headed by a
> `bin/` script or referencing `$AGENTS_MAIN_ROOT` bypasses RTK wrapping
> unconditionally (`isAgentsEmit` guard). This ensures workflow-critical plumbing
> runs at full fidelity regardless of RTK being on or off.

### 10. technique: Re-review after a code change sends the reviewer only the changed tests plus tests covering changed files, falling back to a full review when no manifest exists or the delta exceeds 50% of staged tests.
file: `docs/history.md`
> it falls back to a full review when no manifest exists, an implementation change has no covering test, the header map is unavailable, or the delta exceeds 50% of the staged tests.
file: `hooks/workflow-gate/review-scope-delta.js`
> const LARGE_CHANGE_REVIEW_RATIO = 0.5;

### 11. instance: Cross-provider adversarial planning: Claude drafts and Codex reviews turn by turn until both agree, with Claude's own reviewer subagent as visible fallback when Codex is unavailable. (unmeasured)
file: `README.md`
> **Two AI providers, one planning loop** — Claude drafts and Codex (OpenAI) reviews adversarially, turn by turn, until both agree. The blind spots one model carries, the other catches.

### 12. instance: Outline planning is forced to stay at direction level (2-3 mutually exclusive approaches, no file paths or step sequences) before a detailed plan is written. (unmeasured)
file: `README.md`
> `/make-outline-plan` runs outline-planner + outline-reviewer subagents to surface
> 2–3 mutually-exclusive high-level directions (file paths and step sequences explicitly
> forbidden — direction only)

### 13. technique: Workflow judgments go first to a cheap typed classifier; only keys below a per-direction confidence threshold go to the LLM subagent (skip a planning stage needs 0.9, run needs 0.7), and any failure resolves to the costlier-but-safe side.
file: `hooks/lib/jev/registry.js`
>     mode: "production",
>     confidence_threshold_by_answer: { true: 0.9, false: 0.7 },
>     short_circuit_answer: false,
>     backup_subagent: "plan-skip-judge",
>     fallback: "run",
file: `docs/architecture/jev.md`
> - **Per-direction thresholds**: a skip point demands more confidence to skip a
>   planning stage than to run it, because a wrong skip loses a review while a
>   wrong run only costs time. Complexity never adopts Jev's "absent" until data
>   sets a threshold: a wrong low loses quality, a wrong high costs a model tier.
file: `docs/architecture/jev.md`
> - **Fail-safe direction**: any failure resolves to the costlier-but-safe side —
>   `S0-undecidable` (highest routing level) for complexity, "run the stage" for
>   a skip. Jev can remove a subagent call; it cannot remove a planning stage on
>   a failure.

### 14. instance: The classifier was adopted only after a shadow period in which it answered alongside the LLM judge, the LLM's answer was used and both were logged for agreement; per-point shadow mode remains as a data-only rollback. (unmeasured)
file: `docs/architecture/jev.md`
> A shadow period (#2460, under #2457) collected the agreement data
> that justified adopting Jev's answers; Jev shadow mode (Jev answers, only the
> log keeps it, the subagent decides) remains as a per-point fallback.
file: `docs/architecture/jev.md`
> - **By data**: Jev's adoption. Setting a point's `mode` to `"shadow"`, raising
>   a threshold, or setting `JEV=off` returns the judgment to the subagent, with
>   no other change.

### 15. technique: The external-classifier circuit breaker splits failures by cause: transport failures share one scope across all points, bad responses get a per-point scope; 3 consecutive failures open it for ten minutes (600000 ms), then one trial call with a 30000 ms window.
file: `hooks/lib/jev/breaker.js`
> const FAILURE_THRESHOLD = 3;
> const OPEN_MS = 600000;
> // Longer than one probe + query, so a concurrent dispatch cannot start a second trial.
> const TRIAL_MS = 30000;
file: `docs/architecture/jev.md`
> - **Circuit breaker, by cause**: transport failures (unreachable, timeout, HTTP
>   error) count in one scope shared by every point, because a sick Jev is sick
>   for all of them. A `bad-response` — an answer set the adapter cannot map —
>   counts in a scope of its own per point, so one point's bad answers never
>   block another. Three consecutive failures open a scope for ten minutes.

### 16. technique: Complexity is split into signals and routing: the LLM judge may emit only signal IDs (never a level), code maps signals to a per-stage high/low model tier, file-count and installer signals are computed in code, and any unknown output routes every stage to high.
file: `skills/_shared/judge-task-complexity.md`
> Routing authority lives in `hooks/workflow-state/complexity-routing.js`: it maps a signal set to a per-stage `high`/`low` level. Emit the signals you observe; never emit a level.
file: `skills/_shared/judge-task-complexity.md`
> Deterministic: the change spans 8 or more files, computed in code at `write_code` from the WCD-2 file list. The judge never emits it, and it is not produced before `write_code`.
file: `agents/complexity-judge.md`
> - Never emit preamble, explanation, or trailing text — the single `SIGNALS:` line is your entire output; `bin/workflow/normalize-judge-signals` keeps only that line and degrades unknown IDs or extra lines to `S0-undecidable`.

### 17. technique: Rules carry an injection scope because unconditional rules cost context in every session: rules needed by one skill are disabled with a never-matching `paths:` glob plus marker and are Read explicitly by their owning skills; a live-loader test confirmed suppression.
file: `docs/architecture/claude-code/rules-injection.md`
> Unconditional injection is not free: every such rule consumes context in sessions that
> will never act on it, and a rule that only one skill ever needs is pure noise everywhere
> else. The scope of a rule is therefore a design decision, not an accident of whether
> someone remembered to write frontmatter.
file: `hooks/lib/rules-injection-policy.js`
> const ON_DEMAND_TOKEN = ".on-demand-only/never-match";
file: `docs/architecture/claude-code/rules-injection.md`
> The real-loader gate `tests/hooks/TL3-rules-injection-off-switch.sh` returned **G-PASS**: the
> reserved token genuinely suppresses auto-injection in a live session, with no `S-LEAK`
> and no missing receipt.

### 18. technique: Because general-purpose subagents do not inherit the injected rules, a PreToolUse hook on Agent/Task appends a canonical directive to every dispatch prompt telling the subagent to Read the shell-command rule and report blocked commands.
file: `hooks/subagent-dispatch-prompt.js`
> // hooks/subagent-dispatch-prompt.js — PreToolUse (Agent|Task) hook. Appends the canonical line of
> // rules/shell-commands.md "Subagent Dispatch Prompts" to a dispatch prompt that lacks it, via
> // updatedInput; a JSON-object prompt gets it under the reserved dispatch_directive key instead.
> // Never returns a permission decision; every failure is a passthrough (fail-open).
file: `docs/architecture/claude-code/rules-injection.md`
> Two shapes exist. **Named dispatch** sets `subagent_type` to an agent backed by an
> `agents/*.md` system prompt; that context receives the `EXPECTED_UNCONDITIONAL` rule
> bodies verbatim, exactly as the main conversation does. **General-purpose dispatch**
> omits `subagent_type` and runs with `mode: "default"`; it does not.

### 19. technique: A supervisor reviewer gets an assembled input instead of the raw transcript (which exceeded the 1,048,576-character limit): user utterances from the whole session, actions only since a per-mode cursor that advances on success, with over-limit input failing rather than truncating.
file: `docs/architecture/claude-code/supervisor-codex-input.md`
> - Size: a long session's transcript easily exceeds the Codex input limit (1,048,576 characters), so the run failed or was silently degraded.
> - Signal: most of the raw JSONL is tool output, system reminders and metadata; the facts a reviewer needs — what the user asked for and what the session actually did — were a small fraction of it.
file: `docs/architecture/claude-code/supervisor-codex-input.md`
> - User utterances are collected over the whole transcript. The user's intent does not expire: a request made at the start of the session still binds what happens at the end.
> - Actions (commands, edits, skill/agent invocations, sentinels, hook blocks) are collected only from the transcript cursor onward. Earlier actions were already reviewed by the previous run of the same mode.
file: `docs/architecture/claude-code/supervisor-codex-input.md`
> - The cursor advances only when the engine reports `STATUS: SUCCESS`. A failed or skipped run leaves it in place, so the next run re-reviews the same range — duplication is preferred over a blind spot.
file: `docs/architecture/claude-code/supervisor-codex-input.md`
> A very long session can exceed the limit even after assembly. The engine then reports an explicit `STATUS: FAILED` with `reason: input too large: ...` rather than truncating: a truncated input would look like a complete review.

### 20. idea: A model-written progress note given to a reviewer must be labelled as the model's own record, not evidence, and checked against observed actions, never the reverse.
file: `docs/architecture/claude-code/supervisor-codex-input.md`
> - `session-progress.md` (the session's root file, [progress-file.md](progress-file.md)) is read the same way and capped at 64KiB, with a truncation note. Its heading line says the model wrote it and it is not evidence: the reviewer checks it against the actions, never the other way round.

### 21. technique: Two channels carry knowledge across compaction and sessions: hooks append machine-written handoff records (compactions, gate blocks, verdicts) to a locked state file the model cannot write, while the model rewrites a progress file of current state, decisions and rejected approaches, prompted by hooks.
file: `docs/architecture/claude-code/state-handoff-record.md`
> A state handoff record is that machine-written fact. It is an event of kind `state_handoff_record`, appended to the session's own state file by hooks and skill procedures, never by the model directly.
file: `docs/architecture/claude-code/state-handoff-record.md`
> The state root also stays out of the model's reach: `placement-guard.js` refuses direct writes there, so a misbehaving session cannot rewrite its own gate blocks or audit verdicts.
file: `docs/architecture/claude-code/progress-file.md`
> `session-progress.md` is the main conversation's own record of it: one Markdown file per workflow, rewritten in place by the model, read back after a compaction, by `/resume-session --from`, and by the supervisor codex engine. Hooks never write its body; they only create it from the template and ask the model to update it (the **progress request**).
file: `docs/architecture/claude-code/progress-file.md`
> Subagents never write the file: only the main conversation holds the context the file preserves.

### 22. technique: When resuming an interrupted session, the CLI writes the old transcript tail to a capped file and a subagent summarizes it in at most 15 lines, so the raw transcript never enters the resuming context.
file: `skills/resume-session/scripts/summarize-transcript-tail.md`
> The CLI never reads the tail into this conversation — it writes a capped file and returns only the path, so the raw transcript stays out of the resuming session's context. Launch a `general-purpose` subagent with the brief below, substituting `<path>` with `transcript_tail.path`.
file: `skills/resume-session/scripts/summarize-transcript-tail.md`
> Report, in at most 15 lines:

### 23. technique: Plan and test review loops are capped at 2 rounds plus 1 extension (3 maximum), and a reviewer concern tagged as an upstream inconsistency pauses the loop for a user decision instead of letting the downstream planner settle it.
file: `skills/_shared/codex-review-loop.md`
> CAP=2 / MAX_EXTENSIONS=1 — the same 2+1 round cap as the planner formats (#2276): at most CAP + MAX_EXTENSIONS = 3 rounds; no code path allows a 4th.
file: `skills/_shared/codex-review-loop/upstream-inconsistency-pause.md`
> A reviewer tags a deviation from a prior-step decision, an upstream contradiction or an upstream gap with `[upstream-inconsistency …]` (format and recommend rules: [`skills/_shared/priority-hierarchy/core.md`](../priority-hierarchy/core.md)).
> A downstream plan step never settles such a concern alone, so the loop pauses for the user's decision.

### 24. technique: Outbound text is scanned for private information at every exit (edits, commits, forge issue/PR writes); because hooks see only the literal Bash command, wrapper scripts that call `gh` must self-scan and treat warnings as blocks.
file: `hooks/scan-outbound.js`
> // Claude Code PreToolUse hook: check Edit/Write content for private information
file: `docs/scan-outbound.md`
> **Wrapper-script blind spot:** `gh` / `gh api` calls issued from *inside* wrapper scripts — multi-process chains such as `run-completion.sh` → `clarify-commit-scope.sh` → `gh issue create` — are invisible to `scan-outbound.js`. The hook inspects only the literal Bash-tool command string, never what a subprocess does internally. The convention below closes that gap.
file: `docs/scan-outbound.md`
> - **Fail-closed**: warn-tier scanner results are treated as blocks, identically to hard violations — these scripts run non-interactively, so there is no user to ask. An unresolvable scanner or a usage error also blocks. See `## Scanner Exit Codes` for the code table.

### 25. instance: Subagent dispatch defaults to parallel in one message; serial dispatch must carry a one-line stated dependency, and an unsure shared target is treated as dependent. (unmeasured)
file: `skills/_shared/subagent-concurrency.md`
> - Unsure whether a target is shared → treat as dependent, use SC-S.
> - Issue every independent dispatch in a single assistant message, as multiple tool
>   calls (`run_in_background: false`); never split across turns.
file: `skills/_shared/subagent-concurrency.md`
> - Serial without this annotation is a defect: parallelize per SC-P or add the annotation.

### 26. instance: Prompt files are held to written style rules: imperative one-line directives, procedures over 3 steps moved into CLIs, at most 2 examples per concept, no re-listing of literals hooks already block, and every absolute claim backed by the gate that enforces it. (unmeasured)
file: `rules/prompt.md`
> If a procedure has more than 3 steps, move it to `bin/<tool>` or `skills/<name>/lib/`.
> SKILL.md calls the CLI; it does not inline the steps.
file: `rules/prompt.md`
> At most 2 examples per concept. More examples belong in the hook source (machine-checked)
> or in a `bin/` script (executable and testable).
file: `rules/prompt.md`
> Back every absolute claim (`unconditionally`, `always`, `regardless of`) with the gate or hook that guarantees it, or state the condition it holds under.

### 27. instance: Findings unrelated to the current task are filed as issues immediately rather than deferred, because anything held only in session context is lost when the session ends; one session maps to one issue. (unmeasured)
file: `rules/mid-workflow-findings.md`
> Defer the implementation to a separate session; never defer the filing itself. A finding that exists only in this session's context is lost when the session ends.

### 28. instance: The agent escalates to the user only when its tool path is blocked, presents one command at a time, and bundles 2 or more dependent non-destructive steps into one fail-fast script; system-state-changing commands always escalate, enforced by a hook. (unmeasured)
file: `rules/user-escalation.md`
> - Attempt execution via the appropriate tool(s) before asking the user.
> - Escalate only when the tool path is genuinely blocked.
> - Do NOT repeat the same ask. If repetition seems needed, find a different approach — not a re-packaging of the same blocked action.
file: `rules/user-escalation.md`
> - When ≥ 2 dependent non-destructive steps are unavoidable, bundle them into a single
>   script instead of N separate asks.

### 29. instance: A decomposition rubric scores five structural signals (separate deliverables, ordering dependency, orthogonal subsystems, distinct risk, user-stated phases); 2 or more proposes splitting the task, never without user confirmation, and ambiguity fails toward the smaller scope. (unmeasured)
file: `skills/_shared/judge-decomposition.md`
> - 2 or more signals triggered → `wf-meta` (propose to user — NEVER auto-switch without confirmation)
> - 0–1 signals → `wf-code` (proceed silently, no user prompt)
> - Parse failure or ambiguous context → `wf-code` (fail toward smaller scope)
