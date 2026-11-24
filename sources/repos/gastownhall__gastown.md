---
repo: gastownhall__gastown
url: https://github.com/gastownhall/gastown
commit: 466aa41c83ee73b1fa0eb79eb9d172fb1eca9476
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/why-these-features.md, docs/concepts/propulsion-principle.md, docs/concepts/heartbeats.md, docs/HOOKS.md, docs/design/polecat-self-managed-completion.md, docs/design/plugin-system.md, docs/design/dog-infrastructure.md, docs/design/scheduler.md, templates/polecat-CLAUDE.md, internal/hooks/config.go, internal/cmd/prime.go, internal/cmd/tap_polecat_stop.go, internal/cmd/tap_guard_dangerous.go, internal/cmd/seance.go, internal/boot/boot.go, plugins/stuck-agent-dog/plugin.md, plugins/compactor-dog/plugin.md, gt-model-eval/README.md, gt-model-eval/MAINTENANCE.md, gt-model-eval/promptfooconfig.yaml]
---
Gas Town is a Go orchestrator for many concurrent coding-agent sessions (Claude Code, Codex, Copilot and others) in tmux, with work state kept in a git-backed issue ledger, role-specific lifecycle hooks, supervisor agents that patrol worker health, and a merge queue.

## Items

### 1. technique: When the context is about to compact, the session is replaced by a fresh one that receives a handoff and re-reads its assigned work at startup, instead of compacting in place
file: `internal/hooks/config.go`
> // Crew workers get auto-session-cycling on PreCompact: instead of compacting
> // context (which degrades quality), the session is replaced with a fresh one.
> // The successor picks up hooked work via SessionStart hook (gt prime --hook).
file: `internal/hooks/config.go`
> Command: gtCommand("gt handoff --cycle --reason compaction"),

### 2. technique: After compaction or resume, the startup hook injects a short recovery line plus one critical reminder rather than the full role block, so the agent does not re-announce and restart its task
file: `internal/cmd/prime.go`
> // runPrimeCompactResume runs a lighter prime after compaction or resume.
> // The agent already has full role context in compressed memory. This just
> // restores identity and injects any new mail. It deliberately skips
> // setupPrimeSession and findAgentWork (which hit Dolt) to stay fast
> // enough for non-Claude runtimes with short hook timeouts.
> //
> // Unlike the full prime path, this outputs a brief recovery line instead of
> // the full AUTONOMOUS WORK MODE block. This prevents agents from re-announcing
> // and re-initializing after compaction. (GH#1965)
file: `internal/cmd/prime.go`
> // Remind polecats about gt done — after compaction the agent may have lost
> 	// the formula checklist and forgotten that gt done is required to submit work.
> 	// Without this, polecats finish implementation and sit at the prompt forever.

### 3. technique: A Stop hook is a safety net for agents that finish but forget to submit: if the worker has unsubmitted commits and has not already exited, the hook runs the completion command itself
file: `internal/cmd/tap_polecat_stop.go`
> Safety net for the "idle polecat" problem: polecats that finish work
> but forget to call gt done before the session ends.
> 
> This command is designed to run from a Claude Code Stop hook. It checks:
> 1. Whether this is a polecat session (GT_POLECAT env var)
> 2. Whether gt done has already run (heartbeat state is "exiting" or "idle")
> 3. Whether the polecat has commits, stashes, or non-runtime dirty work

### 4. technique: A PreToolUse hook blocks irreversible shell commands (sudo, system package installs, rm -rf /, force push, hard reset, DROP TABLE) by exiting with code 2, while allowing safer variants
file: `internal/cmd/tap_guard_dangerous.go`
> This guard blocks operations that could cause irreversible damage:
>   - sudo <anything>      (agents must never elevate privileges)
>   - apt/apt-get/dnf/yum/pacman install (system package managers)
>   - brew install          (Homebrew package installs)
>   - pip install --system  (system-level Python installs)
>   - npm install -g        (global npm installs)
>   - gem install           (system-level Ruby installs)
>   - rm -rf /             (only blocks root target; rm -rf ./build/ is allowed)
>   - git push --force/-f  (--force-with-lease is allowed)
>   - git reset --hard
file: `internal/cmd/tap_guard_dangerous.go`
> The guard reads the tool input from stdin (Claude Code hook protocol)
> and exits with code 2 to block dangerous operations.

### 5. technique: A successor agent can question its predecessor by forking and resuming the old session read-only, instead of parsing its logs
file: `internal/cmd/seance.go`
> Instead of parsing logs, seance spawns a Claude subprocess that resumes
> a predecessor session with full context.
file: `internal/cmd/seance.go`
> The --talk flag spawns: claude --fork-session --resume <id>
> This loads the predecessor's full context without modifying their session.

### 6. technique: A cheap ephemeral triage agent is spawned fresh on each daemon tick to make one decision (wake the supervisor agent or not) and exit, so no context accumulates and idle periods cost few tokens
file: `internal/boot/boot.go`
> // Boot is a dog that runs fresh on each daemon tick, deciding whether to wake/nudge/interrupt
file: `docs/design/dog-infrastructure.md`
> Boot is a narrow, ephemeral AI agent that:
> - Runs fresh each daemon tick (no accumulated context debt)
> - Makes a single decision: should Deacon wake?
> - Exits immediately after deciding

### 7. technique: A model-downgrade eval for supervisor roles separates directive tests from neutral-context tests, checks structured JSON against allowed actions, and caps cost at 0.10 and latency at 15000 ms per test; 94 cases, no results published
file: `gt-model-eval/README.md`
> Each test provides a **neutral** role_context with NO answer hints. These measure whether the model can derive the correct action from shell output evidence alone — the key signal for downgrade decisions.
file: `gt-model-eval/README.md`
> **Total: 94 test cases** (82 Class B + 12 Class A) across 4 patrol roles.
file: `gt-model-eval/promptfooconfig.yaml`
> # Action must be one of the allowed actions for this step
>     - type: javascript
>       value: |
>         const parsed = JSON.parse(output);
>         const allowed = JSON.parse(context.vars.allowed_actions);
>         return allowed.includes(parsed.action);
>     # Cost ceiling per test (adjust per tier)
>     - type: cost
>       threshold: 0.10
>     # Latency ceiling
>     - type: latency
>       threshold: 15000

### 8. instance: "Agent decides, Go transports": deterministic code moves data and dispatches, judgment calls (is this agent stuck or thinking?) are left to agents (unmeasured)
file: `docs/design/plugin-system.md`
> ### ZFC: Zero Framework Cognition
> > Agent decides. Go transports.
file: `docs/design/dog-infrastructure.md`
> 3. **Observation requires intelligence** - Distinguishing "agent composing large
>    artifact" from "agent hung on tool prompt" requires reasoning.

### 9. instance: Workers are told their session can die at any time and must write findings to the shared work record as they go, because analysis exists only in the context window (unmeasured)
file: `templates/polecat-CLAUDE.md`
> Your session can die at any time. Code survives in git, but analysis, findings,
> and decisions exist ONLY in your context window. **Persist to the bead as you work:**

### 10. instance: Every worker session must end with an explicit submit or close; otherwise the liveness patrol re-opens the task and re-dispatches it, which the template says caused spawn storms of 6-7 workers on one task (unmeasured)
file: `templates/polecat-CLAUDE.md`
> **DO NOT** exit without closing the bead. Without an explicit `bd close`, the witness zombie
> patrol resets the bead to `open` and dispatches it to a new polecat — causing spawn storms
> (6-7 polecats assigned the same bead).

### 11. instance: Never declare an agent stuck from one heartbeat source; cross-check live session activity first, since a stale store on a live session is a write divergence, not a hang (unmeasured)
file: `docs/concepts/heartbeats.md`
> - **Monitoring scripts:** never declare an agent stuck from a single store.
>   Cross-check tmux session activity (`tmux display-message -p
>   '#{window_activity}'`) before escalating — a live session with a stale
>   store is *heartbeat-write divergence*, not a stuck agent.

### 12. instance: A supervisor agent prompt hard-limits which sessions it may act on and forbids widening scope by its own judgment (unmeasured)
file: `plugins/stuck-agent-dog/plugin.md`
> **This scope is absolute.** Do NOT extend it based on your own judgment. The bash
> scripts enumerate exactly the sessions you should check. If a session does not
> appear in `CRASHED[]` or `STUCK[]` arrays, it does not exist for your purposes.

### 13. technique: Gas Town's scheduler caps concurrent polecats (max_polecats) and counts every polecat, scheduled or slung directly, because API rate limits, memory and CPU are shared; its docs say direct dispatch for convoys under 5 issues, the cap for 5+
file: `docs/design/scheduler.md`
> Without the scheduler, slinging N beads spawns N polecats simultaneously, exhausting API rate limits, memory, and CPU. The scheduler introduces a governor: beads enter a waiting state and the daemon dispatches them incrementally, respecting a configurable concurrency cap.
file: `docs/design/scheduler.md`
> ### Active Polecat Counting
>
> Active polecats are counted by scanning tmux sessions and matching role via `session.ParseSessionName()`. This counts **all** polecats (both scheduler-dispatched and directly-slung) because API rate limits, memory, and CPU are shared resources.
file: `docs/design/scheduler.md`
> ### When to Use Which
>
> - **Small convoys (< 5 issues)**: Direct dispatch (default, max_polecats=-1)
> - **Large batches (5+ issues)**: Set `scheduler.max_polecats` for capacity-controlled dispatch
decision: harness-engineering/8 (condition): Sets the cap at shared constraints (rate limits, memory, CPU), counted across all dispatch paths, and states a batch size below which no cap is used.
