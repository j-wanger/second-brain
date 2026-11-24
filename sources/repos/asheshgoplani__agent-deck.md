---
repo: asheshgoplani__agent-deck
url: https://github.com/asheshgoplani/agent-deck
commit: f7017710f879f2a232c1616ff43dded8247573e1
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, bench/REPORT.md, conductor/conductor-claude.md, conductor/HEARTBEAT_RULES.md, docs/status-detection.md, docs/recall.md, docs/rfc/EVALUATOR_HARNESS.md, docs/design/completion-delivery-recovery.md, docs/codex-submit-retry.md, tasks/lessons.md, skills/agent-deck/references/goal.md, skills/agent-deck/references/self-improvement.md, skills/agent-deck/references/retro.md, skills/agent-deck/references/retro-metrics.md, skills/agent-deck/references/repro-contract.md, skills/agent-deck/references/sub-agents.md, skills/agent-deck/scripts/goal/manager.py, skills/agent-deck/scripts/goal/prompts/worker.md, skills/agent-deck/scripts/self-improvement/distill.py, skills/agent-deck/scripts/self-improvement/file-issues.sh, internal/ui/clear_on_compact.go, internal/session/conductor_heartbeat_tick.go, internal/session/instance.go, internal/recall/paths.go, internal/recall/schema.go]
---
Go terminal and web "mission control" that runs many coding agents (Claude Code, Codex, Gemini, OpenCode and others) in tmux sessions, detects each one's status, and adds persistent "conductor" agents that watch the fleet, answer or escalate waiting sessions, pursue goals under an external verifier, and mine their own transcripts for bugs.

## Items

### 1. finding: A conductor driven by an hourly self-check cron returned the same [STATUS] reply for up to 18 consecutive checks with no progress, and wrote "ESCALATE" without any escalation happening, because nothing outside it checked for done
file: `skills/agent-deck/references/goal.md`
> | b9403638 | **18** | yes |
>
> Eighteen hours of cron firing the same prompt, the conductor returning the same `[STATUS]` reply, with no progress and no real escalation. The conductor literally said `next=finish completes -> ESCALATE for user` and didn't actually escalate, because the string "ESCALATE" had no mechanism behind it.
file: `skills/agent-deck/references/goal.md`
> - **No external done-condition.** The conductor trusted agent-deck's `status: running` field, which means "tmux pane alive" not "work happening."
> - **No external verifier.** No process independent of the conductor was checking whether the goal had been achieved.
limits: observed in 4 transcripts of one conductor (5, 5, 15 and 18 checks); found by the repo's own transcript analysis; no controlled comparison.

### 2. technique: Long-running goals split worker, verifier and manager: done is a shell command's exit code run by a cron'd manager, never the worker's claim; progress is a receipt line in a task log; no receipt past an idle limit triggers a nudge, then escalation, then a cycle cap
file: `skills/agent-deck/scripts/goal/manager.py`
>     1. Run the goal's done_cmd. If exit 0 → mark done, stop worker.
>     2. Read task-log.md tail; look for receipts newer than what we've
>        already seen. A STUCK receipt escalates and stops the worker.
>     3. No new receipt and idle longer than max_idle_seconds → nudge.
>     4. If nudges_sent >= escalate_after → write a stuck bundle, log loudly.
>     5. If cycles_completed >= max_cycles → finalize as failed.
file: `skills/agent-deck/references/goal.md`
> 1. **Three entities, not one.** Worker (does the work). Verifier (judges done). Manager (decides when to nudge). Collapsing any two into one creates conflict of interest — the bug we observed for 18 hours.

### 3. technique: A stall nudge restates the last receipt and the fresh verifier result, then forces one of three choices within 5 minutes: change angle, verify and report an external blocker as STUCK, or write STUCK and exit
file: `skills/agent-deck/scripts/goal/manager.py`
>         f"The manager just re-ran the done-condition: NOT YET MET.\n"
>         f"\n"
>         f"Pick ONE within the next 5 minutes:\n"
>         f"  a) Try a different angle. The previous direction didn't produce a receipt — what's a different decomposition of the goal?\n"
>         f"  b) If you're waiting on something external (CI, review, third-party), VERIFY it's actually blocking (don't assume — check), then write STUCK with the specific external blocker.\n"
>         f"  c) If you've genuinely tried everything, write STUCK: <reason> to task-log.md and exit cleanly. The manager will escalate to the user.\n"

### 4. technique: An opt-in no-progress cap counts consecutive empty wakes, then escalates or stops; wakes back off by doubling, a worktree content-hash change can count as progress, and the verifier is skipped while the worktree is unchanged since it last failed
file: `skills/agent-deck/scripts/goal/manager.py`
>     no_progress_cap N      after N consecutive empty turns (a due idle
>                            wake with no progress) the goal escalates, or
>                            with no_progress_action "stop" ends as failed
>                            and stops the worker. Wakes then wait a doubling
>                            backoff window (no_progress_backoff_base_seconds,
>                            default max_idle_seconds; 2x, 4x, ...).
>     worktree_progress      a change of the worktree content hash counts as
>                            progress too. A new receipt always does.
>     worktree_gate          a quiet tick skips done_cmd while the worktree
>                            hash equals the one it last failed on; with the
>                            cap on, a wake is skipped after 2 delivered wakes
>                            over the same unchanged failed worktree.

### 5. technique: A goal's token budget counts input, output and cache-write tokens but not cache reads, which grow with conversation length rather than work; a cap whose usage cannot be read is logged once as unmeasured instead of enforced
file: `skills/agent-deck/scripts/goal/manager.py`
>     """Tokens the worker session used so far (input, output and cache
>     write), read from `agent-deck costs sessions --json`. Cache reads are
>     left out: every turn re-reads the cached context, so they grow with the
>     conversation length rather than with the work done, and would end a long
>     run long before its real spend. 0 when the
file: `skills/agent-deck/scripts/goal/manager.py`
>                 record_event(goal, "budget_unmeasured", "worker token use unavailable; max_tokens not enforced until it is")

### 6. technique: A proactive context /clear for a long-lived orchestrator fails closed: it arms only when the context window is established (explicit override or harness-reported), not inferred from the model id, and logs the disarm reason once per session
file: `internal/ui/clear_on_compact.go`
> // The /clear is destructive: it discards the conductor's context on the
> // strength of a percentage. So the decision fails closed on the denominator.
> // A window inferred from the model id is a guess — the same id has been seen
> // on 200k and 1M sessions (issue #2026), and a guess that is too small fires
> // the /clear at a fraction of the real window, on a 60s cooldown.
file: `internal/ui/clear_on_compact.go`
> 	case u.Inferred:
> 		return false, fmt.Sprintf("context window inferred from model id %q, not established; %s to arm the proactive /clear", a.Model, ctxtext.WindowRemedy())

### 7. technique: An orchestrator agent's heartbeat wake is sent only when something is actionable (a waiting or errored child, or pending inbox records) and that set differs from the last delivered heartbeat, so an unchanged fleet costs no model turn
file: `internal/session/conductor_heartbeat_tick.go`
> // BuildHeartbeatTick returns the message to send ("" = skip this tick) and the
> // state to persist. A tick is delivered only when there is something to act on
> // (a waiting or errored session, or undrained inbox records) AND that set
> // differs from the last delivered tick.
file: `internal/session/conductor_heartbeat_tick.go`
> 	if !in.InboxError && next.Fingerprint == prev.Fingerprint {
> 		return "", next

### 8. technique: Agent status comes first from harness lifecycle hooks, trusted only while fresh (2 minutes for Claude, 20 s/5 s for Codex running/waiting, 30 s for OpenCode's event stream), then falls back to classifying the terminal frame, scored against a golden pane corpus
file: `internal/session/instance.go`
> 	hookFastPathWindow             = 2 * time.Minute
> 	codexHookRunningFastPathWindow = 20 * time.Second
> 	codexHookWaitingFastPathWindow = 5 * time.Second
file: `internal/session/instance.go`
> 	// opencodeSSEFreshnessWindow bounds how long an SSE-derived status stays
> 	// authoritative without stream traffic (issue #1614). OpenCode heartbeats
> 	// its /event stream roughly every 10s, and the watcher refreshes the
> 	// timestamp on every received line, so 30s of silence means the stream
> 	// (and likely the process) is gone — fall back to tmux polling.
> 	opencodeSSEFreshnessWindow   = 30 * time.Second
file: `docs/status-detection.md`
> The pure oracle for the frame layer is `tmux.ClassifyPaneFrame(tool, frame)`
> (`internal/tmux/frame_classify.go`); it is scored against the golden pane
> corpus in `internal/tmux/testdata/status_corpus` by `pane_corpus_test.go`.

### 9. technique: Agents analyze their own past transcripts: a no-LLM distiller keeps user text, abbreviated tool calls, tool errors and assistant text and drops other records; one LLM session per transcript writes a report, a synthesizer merges them, and filing is blocked unless an independent auditor returns SAFE_TO_SHARE
file: `skills/agent-deck/scripts/self-improvement/distill.py`
> Keeps: user text, tool_use (name + abbreviated args), tool errors, assistant text.
> Drops: permission-mode, queue-operation, attachment, file-history-snapshot,
>        ai-title, pr-link, last-prompt, system, non-error tool_results.
file: `skills/agent-deck/scripts/self-improvement/file-issues.sh`
>     if [[ "$VERDICT" != "SAFE_TO_SHARE" ]]; then
file: `skills/agent-deck/references/self-improvement.md`
> Layer 1 catches deterministic patterns (paths, tokens, IPs, UUIDs). Layer 2 catches contextual identifiers (people's names, internal project names, company-specific phrasing). Layer 3 is adversarial fresh-eyes review with no knowledge of what was redacted. Each layer covers the others' blind spots.

### 10. finding: The transcript distiller compressed about 30x across 7 conductors and 83 transcripts of different kinds, and an end-to-end first analysis run cost about $5 and 35 minutes per conductor
file: `skills/agent-deck/references/self-improvement.md`
> Compiled from the first end-to-end run (May 2026, 7 conductors, 83 transcripts):
file: `skills/agent-deck/references/self-improvement.md`
> - **Compression: ~30× consistently** across conductors with very different content (CLI work, business orchestration, research). The distiller's filter generalizes.
file: `skills/agent-deck/references/self-improvement.md`
> | End-to-end first run, one conductor | ~$5, ~35 min |
limits: one run; figures are approximate ("~"); the cost table is a "typical run" estimate; whether distillation loses findings is not measured.

### 11. technique: Agent memory splits durable human intent (hints, tags, links in the profile state.db) from a disposable, machine-global transcript index (recall.db with FTS5) that can be deleted and rebuilt without losing anything a person wrote
file: `internal/recall/schema.go`
> // on. Durable human intent (hints, tags, links) is NOT here; it lives in
> // state.db (internal/statedb/recall_hints.go) because recall.db is
> // disposable and a rebuild must never lose it. The layers built on this
file: `docs/recall.md`
> - **recall.db** (machine-global) holds what is reproducible from
>   transcripts: messages, an FTS5 index, cards, derived summaries. Deleting
>   it costs a rebuild and nothing else.

### 12. instance: The supervisor prompt lets an orchestrator auto-answer only waiting (never running) sessions, always escalates destructive actions, and its heartbeat reply is parsed by tier so only NEED/urgent lines reach the user now and info lines go to a digest (unmeasured)
file: `conductor/conductor-claude.md`
> 4. **Never auto-respond with destructive actions** (deleting files, force-pushing, dropping databases). Always escalate those.
> 5. **Never send messages to running sessions.** Only respond to sessions in "waiting" status.
file: `conductor/conductor-claude.md`
> Your response is parsed by tier: `NEED:` / `[urgent]` lines reach the user now (retired after 3 unanswered cycles), `[info]` lines are batched into a digest, everything else (`[STATUS]`, `AUTO:`) stays local.

### 13. instance: A worker brief must carry a gate block whose first gate is the user journey as literal keystrokes, written before implementation, because a feature was once declared done on analysis and review while nobody pressed the key (unmeasured)
file: `conductor/conductor-claude.md`
>    G0 — the user journey as literal keystrokes — is authored and reviewed **before** any
>    implementation commit, and the deliverable is `RESULTS.md` **plus**
>    `docs/gates/<slug>/VERDICT.md` with all six artifacts committed. A worker that reports
>    "done" with no VERDICT has produced something nobody can review: send it back rather
>    than reading the summary. The rule exists because a feature was once declared done on
>    code analysis, corpus replay and adversarial review while nobody ever pressed the key.

### 14. finding: Polling the status of 100 mixed Claude/Codex/shell agent sessions: the status-loop fix cut list time from 23,600 ms to 486 ms p50 and tmux calls from 4,020 to 102; status pass 80.0% lower.
file: `bench/REPORT.md`
> At 100 sessions, the corrected original-main and health-stack observations are:
file: `bench/REPORT.md`
> | List, ms | 23,600.134 / 27,110.836 | 486.200 / 570.546 | 97.9% lower |
> | List tmux calls | 4,020 / 4,096 | 102 / 102 | 97.5% fewer |
> | Status pass, ms | 1,814.003 / 3,101.156 | 363.218 / 1,001.814 | 80.0% lower |
> | Status tmux calls | 3,485 / 3,526 | 183 / 185 | 94.7% fewer |
file: `bench/REPORT.md`
> This is a comparison of production revisions including both runtime-health and status-loop changes, not an isolated causal estimate of health instrumentation overhead. The corrected fixture verifies the observed Claude/Codex/shell mix after listing. The count reductions support the status-scan improvement; shared-machine timing and only three runs limit precision. Missing original 500-session and resource readings remain unknown. The strict full-baseline comparator is not appropriate for silently accepting that missing coverage.
file: `bench/REPORT.md`
> | Status pass | 50.657 / 60.193 | 363.218 / 1001.814 | 2012.982 / 3435.681 |
limits: N=3 per fleet size on a shared Docker arm64 host, labelled exploratory; agents are local prompt scripts, not live model sessions; compares two production revisions bundling two changes; original 500-session run timed out (censored); at 500 sessions the fixed stack still takes 2.013 s p50 per status pass, over its 250 ms budget.

### 15. instance: Dropped an ambiguous "waiting" status as the worker-finished signal, which left conductors polling artifacts; workers now print a completion sentinel and a `[DONE]` event fires on the Stop hook edge (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **Conductors now get a trustworthy worker-"finished" signal** ([#1186](https://github.com/asheshgoplani/agent-deck/issues/1186)). The worker prints a completion sentinel (`===AGENTDECK_DONE=== status=… summary=…`) and agent-deck emits a real `[DONE] Child finished` event on the Stop hook edge instead of the ambiguous "waiting" status, so conductors no longer have to poll artifacts to know a task finished.
