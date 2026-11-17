---
repo: OrchestratorInc__agent-orchestrator
url: https://github.com/OrchestratorInc/agent-orchestrator
commit: b325d24b741297bf89296e76501d7e09018c4a04
studied: 2026-11-16
files_read: [README.md, CONTEXT.md, docs/architecture.md, docs/adr/0002-secure-interactive-reviewer-gateway.md, backend/internal/lifecycle/reactions.go, backend/internal/reviewgateway/gateway.go, backend/internal/skillassets/using-ao/commands/orchestrator.md]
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
