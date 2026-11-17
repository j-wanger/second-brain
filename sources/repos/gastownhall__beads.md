---
repo: gastownhall__beads
url: https://github.com/gastownhall/beads
commit: dbe6699bb0578dd7b4d511a51c6e05cf9c6b8210
studied: 2026-11-16
files_read: [README.md, AGENTS.md, BENCHMARKS.md, claim.go, cmd/bd/prime.go, cmd/bd/memory.go, cmd/bd/compact.go, internal/compact/compactor.go, internal/compact/haiku.go, internal/storage/issueops/compaction.go, internal/storage/issueops/claim.go, internal/storage/issueops/lease.go, internal/storage/dolt/compact.go]
---
A Dolt-backed dependency-graph issue tracker (`bd`) built as external task memory for coding agents: agents pick unblocked work, claim it atomically, record durable memories, and get workflow context re-injected at session start.

## Items

### 1. idea: Keep an agent's plan as a dependency graph of tasks in an external store rather than markdown TODO lists, so long-horizon work survives context loss
file: `README.md`
> Beads provides a persistent, structured memory for coding agents. It replaces messy markdown plans with a dependency-aware graph, allowing agents to handle long-horizon tasks without losing context.
file: `README.md`
> - Do not use markdown TODO lists for task tracking.

### 2. technique: A session-start hook command re-injects workflow rules and stored memories after context compaction, sized to the harness: ~50 tokens when the MCP server is active, ~1-2k tokens of CLI reference otherwise
file: `cmd/bd/prime.go`
> Automatically detects if MCP server is active and adapts output:
> - MCP mode: Brief workflow reminders (~50 tokens)
> - CLI mode: Full command reference (~1-2k tokens)
>
> Designed for Claude Code, Gemini CLI, and Codex SessionStart hooks to prevent
> agents from forgetting bd workflow after context compaction.

### 3. technique: Injected memories are capped by count and characters at whole-memory boundaries, always emitting at least one, with a banner stating how many were elided and how to retrieve them; compact mode truncates each memory to 150 characters
file: `cmd/bd/prime.go`
> // Caps apply at whole-memory boundaries and at least one memory is always
> // emitted, so a single oversized memory can exceed maxChars rather than
> // vanish.
file: `cmd/bd/prime.go`
> // entries are elided a banner ahead of the entries says how many and how to
> // reach the rest, so a capped prime never silently drops context.
file: `cmd/bd/prime.go`
> v = truncate(v, 150)
file: `cmd/bd/prime.go`
> Large memory sets can exceed what a session-start hook host will ingest,
> and hosts truncate silently.

### 4. technique: Old closed tasks decay by LLM summarization into Summary / Key Decisions / Resolution once closed past a day threshold (help text: 30 days, 70% reduction); the summary is rejected if not shorter, and the original is snapshotted first so it can be restored, contrary to the help text saying content is discarded
file: `cmd/bd/compact.go`
> This is permanent graceful decay - original content is discarded.
file: `cmd/bd/compact.go`
>   - Tier 1: Semantic compression (30 days closed, 70% reduction)
file: `internal/compact/haiku.go`
> **Summary:** [2-3 concise sentences covering what was done and why]
>
> **Key Decisions:** [Brief bullet points of only the most important technical choices]
>
> **Resolution:** [One sentence on final outcome and lasting impact]`
file: `internal/compact/compactor.go`
> if compactedSize >= originalSize {
file: `internal/compact/compactor.go`
> // Archive the original content BEFORE the destructive overwrite, so the
> // compaction is reversible (bd restore reads this snapshot).
file: `internal/storage/issueops/compaction.go`
> if daysClosed < float64(threshold) {

### 5. technique: Compaction also has an agent-driven mode: the tool exports candidates for the agent to summarize and then accepts the agent's summary, so no separate API key or model call is needed
file: `cmd/bd/compact.go`
>   - Analyze: Export candidates for agent review (no API key needed)
>   - Apply: Accept agent-provided summary (no API key needed)
file: `cmd/bd/compact.go`
>   # Agent-driven workflow (recommended)
>   bd compact --analyze --json              # Get candidates with full content
>   bd compact --apply --id bd-42 --summary summary.txt

### 6. technique: Multi-agent task claiming is a compare-and-swap update on a row version, idempotent for the same agent so retries succeed, with a 5-minute lease that dead workers stop heartbeating so the task reverts to ready
file: `internal/storage/issueops/claim.go`
> // ClaimIssueInTx atomically claims an issue using compare-and-swap semantics.
file: `internal/storage/issueops/claim.go`
> // Idempotent: re-claiming an in_progress issue by the same actor is a no-op
> // success (supports agent retry workflows).
file: `internal/storage/issueops/claim.go`
> WHERE id = ? AND row_lock = ? AND status IN (%s)
file: `internal/storage/issueops/lease.go`
> // so a live claim's lease_expires_at always sits in the future. A worker that
> // dies stops heartbeating, its lease_expires_at goes stale, and bd reclaim
> // reverts the issue to ready.
file: `internal/storage/issueops/lease.go`
> const DefaultLeaseTTL = 5 * time.Minute

### 7. technique: The injected session-close protocol states the agent's git authority per environment (stealth, no remote, ephemeral branch, push disabled, team-maintainer profile), conservative by default, with hard constraints taking precedence over the profile
file: `cmd/bd/prime.go`
> closeProtocol = "Before saying \"done\": bd close <completed-ids>; run checks; report git status and proposed handoff (no push - ephemeral branch)"
> profileRule = "Profile model: conservative by default; commit only with explicit user/orchestrator authority"
file: `cmd/bd/prime.go`
> // Hard constraints above (stealth/local-only/ephemeral/no-push) still
> // take precedence over this profile.

### 8. instance: Contributor rules for agents demand end-to-end evidence beyond passing unit tests, and an explicit NOT_ENOUGH_INFO answer where evidence runs out (unmeasured)
file: `AGENTS.md`
> - File an issue when the change warrants one (see above). When you do, use
>   the bug or feature form fields, fill each from evidence, and answer
>   `NOT_ENOUGH_INFO` where the evidence runs out.
> - A human reviews and stands behind every issue and PR an agent drafts.
>   Evidence that the change works end-to-end is required; "unit tests pass"
>   alone is not evidence.
