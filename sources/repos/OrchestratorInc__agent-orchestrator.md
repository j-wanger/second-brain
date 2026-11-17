---
repo: OrchestratorInc__agent-orchestrator
url: https://github.com/OrchestratorInc/agent-orchestrator
commit: b325d24b741297bf89296e76501d7e09018c4a04
studied: 2026-11-16
files_read: [README.md, CONTEXT.md, docs/architecture.md, docs/adr/0002-secure-interactive-reviewer-gateway.md, backend/internal/lifecycle/reactions.go, backend/internal/reviewgateway/gateway.go, backend/internal/skillassets/using-ao/commands/orchestrator.md, AGENTS.md, CLAUDE.md, docs/adr/0003-persistent-chat-provider-host.md, docs/research/persistent-acp-chat-hosts.md, docs/research/interface-handoff-connectors.md, docs/side-chat-6564-reliability.md, docs/scm-observer.md, docs/superpowers/specs/2026-09-20-cloud-pr-review-design.md, docs/superpowers/specs/2026-08-29-agent-owned-model-catalogs-design.md, docs/harness-version-refresh.md, docs/documentation-map.md, backend/internal/skillassets/using-ao/SKILL.md, backend/internal/skillassets/using-ao/commands/review.md, backend/internal/skillassets/using-ao/commands/send.md, backend/internal/skillassets/using-ao/commands/spawn.md, backend/internal/skillassets/using-ao/commands/report.md, backend/internal/domain/report.go, backend/internal/service/report/service.go, backend/internal/adapters/chatdriver/persistenthost/host.go, backend/internal/adapters/chatdriver/persistenthost/acp_journal.go, integrations/grok-bot/skills/ao-rules/SKILL.md, integrations/grok-bot/skills/ao-orchestrator/SKILL.md, .agents/skills/bug-triage/SKILL.md]
deepened: 2026-11-16
---
A local desktop daemon that runs a fleet of third-party coding agents (one per task, each in its own git worktree), watches their PRs, CI and reviews, and routes feedback back to the owning agent.

## Items

### 1. technique: CI failures are pushed to the owning agent as one message with failed check names, URL and a sanitized log tail, telling it to use those first and fetch full logs only if needed
file: `backend/internal/lifecycle/reactions.go`
> msg.WriteString("CI is failing on your PR.\n")
file: `backend/internal/lifecycle/reactions.go`
> // LogTail is raw CI job output; sanitize before it reaches the
> 			// agent's live pane so embedded escape sequences can't drive the
> 			// terminal (the dedup signature stays on the raw bytes). The fence
> 			// grows to contain embedded backtick fences without mutating logs.
file: `backend/internal/lifecycle/reactions.go`
> msg.WriteString("\nUse the included log tail and failure URL first; fetch full CI logs only if you need additional context. Fix the issues and push again.")

### 2. technique: Feedback nudges are deduplicated by a content signature per key with an attempt budget, and a just-in-time guard re-reads session state so nothing is pasted into a blocked or waiting session; suppressed nudges stay undelivered and re-fire later
file: `backend/internal/lifecycle/reactions.go`
> if m.react.seen[key] == sig {
> 		return sendOnceAccounted, nil
> 	}
> 	attempts := m.react.attempts[key]
> 	if maxAttempts > 0 && attempts >= maxAttempts {
> 		return sendOnceAccounted, nil
> 	}
file: `backend/internal/lifecycle/reactions.go`
> // sendOnceSuppressed: the just-in-time guard skipped the paste because the
> 	// session is terminated or awaiting the user (blocked/waiting_input). The
> 	// message did NOT reach the worker; the caller must not mark it delivered so
> 	// it re-fires on the next observation once the session is workable again.
file: `backend/internal/lifecycle/reactions.go`
> // Order: Send → in-memory mutation → durable persist. Sending first means a
> 	// transient persist failure does NOT swallow a real send (the agent saw the
> 	// message; subsequent polls in this process suppress re-sends via the
> 	// in-memory dedup). A persist failure that survives until a daemon restart
> 	// degrades to one extra nudge — preferred over the inverse (persist before
> 	// send, then crash mid-call) which would silently lose a real nudge.

### 3. technique: Review comments are forwarded as a numbered list with file:line, author, thread ID and control-character-stripped bodies, treating comment text as attacker-influenced
file: `backend/internal/lifecycle/reactions.go`
> // Comment bodies are attacker-influenced (anyone who can comment on the
> 		// PR) and get pasted into the agent's live pane; strip control/escape
> 		// chars before formatting them.
> 		body := domain.SanitizeControlChars(c.Body)

### 4. idea: Prompt text or launch flags cannot make an agent that has a shell escape read-only; a reviewer agent needs a capability boundary that exposes only structured reads and fixed side effects
file: `docs/adr/0002-secure-interactive-reviewer-gateway.md`
> Some reviewer CLIs are useful only as visible interactive TUIs. Agy, Continue,
> Devin, Droid, Goose, Kimi, Qwen Code, and Vibe also expose shell escapes or
> other general-purpose tools which cannot be made genuinely read-only by prompt
> text or launch flags. Running one in a worker checkout can execute project
> startup resources, edit files, use Git hooks and filters, commit, push, or read
> unrelated host state.
file: `docs/adr/0002-secure-interactive-reviewer-gateway.md`
> The runtime must reject an isolation request when the platform provider is absent
> or cannot prove its policy. Hiding the checkout, same-user permissions, or prompt
> command filtering is insufficient.

### 5. technique: A reviewer agent runs from a private owner-only root with HOME/XDG/TMP redirected, never the checkout as cwd, bound to an immutable content-addressed manifest of exact run IDs, PR URLs and commit SHAs
file: `backend/internal/reviewgateway/gateway.go`
> // Manifest authorizes a reviewer process for one worker and an exact set of
> // review runs. WorkspacePath is host-side gateway state and is never intended
> // to be exposed as the TUI's working directory.
file: `backend/internal/reviewgateway/gateway.go`
> 		"HOME": e.ConfigRoot, "XDG_CONFIG_HOME": e.ConfigRoot,
> 		"XDG_STATE_HOME": e.StateRoot, "XDG_CACHE_HOME": e.CacheRoot,
> 		"TMPDIR": e.TempRoot, "TEMP": e.TempRoot, "TMP": e.TempRoot,
file: `backend/internal/reviewgateway/gateway.go`
> 	env.ManifestPath = filepath.Join(root, "manifests", hex.EncodeToString(sum[:])+".json")
file: `docs/adr/0002-secure-interactive-reviewer-gateway.md`
> This is an enforceable capability API when invoked, but it is not by itself a
> process sandbox.

### 6. instance: Agent session state stores only durable facts (activity state, termination, PR facts) and derives display status at read time; a failed liveness probe is never treated as death (unmeasured)
file: `docs/architecture.md`
> 1. **Never store display status:** Status is derived from durable facts at read time.
> 2. **Never treat failed probes as death:** A failed probe is a fact, not a termination signal.
file: `docs/architecture.md`
> **Key principle:** Failed probes are NOT proof of death. A session is only terminated when the runtime and process are **both** clearly dead and recent activity doesn't contradict that.

### 7. instance: Messages arriving during an active agent turn are queued and delivered together as one input when the turn completes, with no batch truncation (unmeasured)
file: `docs/architecture.md`
> Chat queues every message in SQLite while a provider turn is active. Completion
> claims the waiting messages in enqueue order and sends them as one provider
> input. A steer claims the same waiting queue and appends its guidance to one
> active turn input.

### 8. technique: Agent processes outlive the orchestrator: each chat session's provider runs in a detached host that one controller attaches to; output produced while detached replays from a 32 MiB buffer (backpressure at the bound) and ACP prompts are journaled to a 256 MiB per-prompt file, so a daemon restart or app update does not interrupt a running turn.
file: `backend/internal/adapters/chatdriver/persistenthost/host.go`
> 	maxDetachedBytes = 32 << 20
file: `backend/internal/adapters/chatdriver/persistenthost/acp_journal.go`
> const maxACPJournalBytes int64 = 256 << 20
file: `docs/adr/0003-persistent-chat-provider-host.md`
> - Exactly one controller may attach. The host retains provider stdin/stdout when
>   that client disconnects, so an active turn continues. A replacement daemon
>   authenticates, takes the exclusive attachment, and does not repeat
>   `initialize` or `thread/resume`. If updater processes overlap, the replacement
>   waits for the old attachment to release instead of launching a rival provider.
> - Provider frames produced while detached are replayed in order from a bounded
>   32 MiB buffer. At the bound, the host applies backpressure instead of silently
>   losing protocol output. Unanswered provider-to-client requests are retained
>   even if a previous daemon received them, then replayed until a controller
>   response is forwarded, so an approval cannot disappear across detach. Codex
file: `docs/adr/0003-persistent-chat-provider-host.md`
>   to a mode-0600, 256 MiB per-prompt journal under the session host directory.

### 9. finding: Turn survival across daemon replacement was verified end-to-end with real providers only for some harnesses: passes with Claude, OpenCode 1.18.15 and Cursor 2026.08.11 (September 1) and Claude and OpenCode again on September 8; Cursor's rerun was blocked by billing, Droid returned HTTP 402, and no claim is made for the rest.
file: `docs/research/persistent-acp-chat-hosts.md`
> Previous PR evidence (September 1) passed with Claude, OpenCode 1.18.15, and
> Cursor 2026.08.11. Fresh September 8 runs passed for Claude and OpenCode. Cursor's
> fresh attempt was blocked during the initial credentialed turn by
> `Upgrade your plan to continue`; this is not a fresh Cursor survival pass.
> Droid previously returned HTTP 402. No authenticated survival claim is made for
> Droid, Kimi, Kimchi, Pi, or OMP. Shared fake-process coverage must not be reported
> as vendor E2E coverage. Current commands and exact final-revision results belong
limits: opt-in E2E with one tool-sleep scenario per provider; number of runs not stated; covers daemon replacement only, not host or machine failure; the eight-harness survival tests otherwise use a fake ACP provider.

### 10. idea: Rendered terminal text is not agent state: approvals and output should come from typed protocol events and replayable provider history, with PTY scrollback kept only for display, because it holds redraws, chrome and uncommitted chunks.
file: `docs/research/interface-handoff-connectors.md`
> PTY scrollback should remain a display/reattachment artifact. It contains redraws, chrome, approval options, and possibly uncommitted chunks, so it must not be parsed into canonical Chat messages. For native TUI visual continuity, keep a bounded terminal snapshot separately, analogous to ACP v2's replacement terminal snapshot.
file: `docs/research/interface-handoff-connectors.md`
> The “once and for all” architecture is one daemon-owned normalized conversation stream with TUI and Chat as replaceable projections. Superset, Claude Agent ACP, Codex ACP, and Gemini all converge on typed interactions plus replayable provider history; none treats terminal text as the source of truth. Until AO's native TUI controllers can feed that same structured stream, the honest guarantee is **lossless at settled provider boundaries**, with explicit interruption semantics for everything else.

### 11. instance: Switching an agent session between controllers as a transaction: freeze input, drain to a provider turn boundary, record a checkpoint, close the source before attaching the target, then replay and verify the checkpoint before committing; `resume` restores context, not the transcript (unmeasured).
file: `docs/research/interface-handoff-connectors.md`
> 1. **Freeze source input.** Only the current controller may write.
> 2. **Drain to a provider boundary.** Chat providers wait for their typed `turn/completed`/stop response. A TUI fallback requires durable idle plus a stable empty composer and no recognized interaction; it must then wait for provider history to converge.
> 3. **Record a checkpoint.** Persist the source's last settled provider turn/item identity and AO's normalized high-water sequence. Streamed chunks are responsive previews; a completed item/message/terminal snapshot is the repair authority.
> 4. **Close the source, then attach the target.** Do not run two writers. For Codex, read/resume native thread history; for ACP, use `session/load` when advertised. `session/resume` alone is context recovery, not transcript recovery.
> 5. **Replay and acknowledge.** Upsert by stable provider item/event ID, verify replay contains the checkpoint, then commit the new interface mode. If a running/queued turn appears, return a retryable “history not settled” result—never skip it. If replay cannot reach the checkpoint, fail the transition and recover the source interface.

### 12. technique: Worker-to-orchestrator reports are typed and delivered by urgency: needs_input and stuck go out at once, a done report waits out a 5 minute settlement window, other reports batch for up to 1 hour, and text is capped at 1000 characters.
file: `backend/internal/domain/report.go`
> 	MaxReportTextCharacters = 1000
> 	// ReportBatchFallback is the fixed informational-report fallback deadline.
> 	ReportBatchFallback = time.Hour
> 	// ReportSettlementWindow is the fixed window opened by a done report.
> 	ReportSettlementWindow = 5 * time.Minute
file: `backend/internal/service/report/service.go`
> 	case domain.ReportDone:
> 		settlementDeadline = now.Add(domain.ReportSettlementWindow)
> 		availableAt = settlementDeadline
> 	case domain.ReportNeedsInput, domain.ReportStuck:
> 		availableAt = now
> 	default:
> 		availableAt = now.Add(domain.ReportBatchFallback)
file: `backend/internal/skillassets/using-ao/commands/report.md`
> `--needs-input` requests immediate non-interrupting delivery. `--stuck`
> requests immediate delivery plus a rate-limited interrupt. Informational work

### 13. instance: Mid-turn steering with an idempotency key: a correction joins the active turn (or starts one if idle) in one atomic operation, and after an uncertain result the caller recovers by the same client message id instead of resending (unmeasured).
file: `backend/internal/skillassets/using-ao/commands/send.md`
> Do not invent a new client message id after an uncertain result. Reusing the
> original id lets the daemon return the durable steering receipt or normal turn
> without delivering the message twice. Recovery confirms the recorded delivery
> outcome, not that the agent acted on the guidance.

### 14. instance: Delegated approvals for an "away" user: a relay agent may accept low and normal risk approvals only with the one-time option, never an allow-always option, and never a high-risk one without the user's yes for that request (unmeasured).
file: `integrations/grok-bot/skills/ao-rules/SKILL.md`
>    - Accept `low` and `normal` approvals with the one-time option (`kind` `allow_once`). Never pick an `allow_always` option: it changes the agent's permissions for good. Never accept a `high` approval without the user's yes for that request.

### 15. instance: A chat front-end agent acts as a relay to the project orchestrator rather than a second planner: it never starts workers in a project with a live orchestrator, because the orchestrator has more context (unmeasured).
file: `integrations/grok-bot/skills/ao-rules/SKILL.md`
> Each project on a host has at most one live **orchestrator**: an agent that plans the project's work, starts and steers workers, and gets their reports. It has more context than you do. You are the user's phone line to it.
file: `integrations/grok-bot/skills/ao-rules/SKILL.md`
> - Never start a worker yourself in a project that has a live orchestrator. Ask the orchestrator instead. With no orchestrator, ask the user whether to start one or to start the worker directly.

### 16. instance: Model lists come from the agent harness itself, in a fixed order of sources (machine-readable command, structured protocol, static snapshot, free text), and discovery never starts an interactive agent or a provider turn (unmeasured).
file: `docs/superpowers/specs/2026-08-29-agent-owned-model-catalogs-design.md`
> 1. A documented machine-readable command owned by the agent.
> 2. A structured local protocol owned by the agent.
> 3. A small manually refreshed static snapshot when runtime discovery would require starting an interactive agent.
> 4. Unrestricted free-text entry when no reliable discovery surface exists.

### 17. instance: An agent filing bug reports keeps the human's observation separate from what it collected, labels its own material "Agent-collected evidence", and marks hypotheses as such (unmeasured).
file: `.agents/skills/bug-triage/SKILL.md`
> Keep agent-discovered information separate from the human report and label it
> **Agent-collected evidence**, even when it confirms the report. Include only relevant
file: `.agents/skills/bug-triage/SKILL.md`
> - A brief explanation of what the evidence supports and its limits. Label hypotheses
>   explicitly; don't present a code-path guess as a confirmed cause.

### 18. instance: Documentation split into a human prose layer and a machine-readable contract layer for agents; generated contracts win over prose, and AGENTS.md is not machine-checked, so its hard rules are enforced by tests (unmeasured).
file: `docs/documentation-map.md`
> The rule of thumb: **if an artifact in the contract layer disagrees with prose,
> generated contracts and their source win** for implemented behavior. Handwritten
> operating rules and skills still need comparison with current code and tests;
> being listed in the contract layer does not make their prose drift-proof.

### 19. instance: An internal AI reviewer's approval carries no merge authority: it does not satisfy required or independent reviews or branch protection (unmeasured).
file: `backend/internal/skillassets/using-ao/commands/review.md`
> AO's review is internal. An AO approval is not a GitHub approval: it does not
> satisfy required or independent-account reviews or branch protection, and it
> does not authorize merging.
