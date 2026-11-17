---
repo: gastownhall__beads
url: https://github.com/gastownhall/beads
commit: dbe6699bb0578dd7b4d511a51c6e05cf9c6b8210
studied: 2026-11-16
files_read: [README.md, AGENTS.md, BENCHMARKS.md, claim.go, cmd/bd/prime.go, cmd/bd/memory.go, cmd/bd/compact.go, internal/compact/compactor.go, internal/compact/haiku.go, internal/storage/issueops/compaction.go, internal/storage/issueops/claim.go, internal/storage/issueops/lease.go, internal/storage/dolt/compact.go, integrations/beads-mcp/CONTEXT_ENGINEERING.md, integrations/beads-mcp/CONTEXT_MANAGEMENT.md, integrations/beads-mcp/src/beads_mcp/server.py, integrations/beads-mcp/src/beads_mcp/models.py, plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md, plugins/beads/skills/beads/SKILL.md, plugins/beads/skills/beads/resources/RESUMABILITY.md, plugins/beads/skills/beads/resources/BOUNDARIES.md, internal/templates/agents/defaults/beads-section.md, docs/multi-agent/coordination.md, docs/workflows/wisps.md, docs/workflows/gates.md, docs/workflows/molecules.md, docs/core-concepts/hash-ids.md, engdocs/COLLISION_MATH.md, engdocs/adr/0003-provenance-event-log.md, engdocs/design/ownership-handoff-contract.md, engdocs/design/otel/otel-architecture.md, engdocs/AGENT_SIGNING.md, ARTICLES.md, NEWSLETTER.md, cmd/bd/merge_slot.go, internal/storage/issueops/provenance.go, internal/storage/issueops/helpers.go]
deepened: 2026-11-16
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

### 9. technique: The MCP server keeps tool and list output small: a lightweight tool catalog with per-tool detail on request, minimal issue records in lists, and lists over 20 results replaced by a 5-item preview, the total count and a hint to filter or call show().
file: `integrations/beads-mcp/src/beads_mcp/server.py`
>     """Discover available beads tools without loading full schemas.
>
>     Returns lightweight tool catalog to minimize context usage.
>     Use get_tool_info(tool_name) for full parameter details.
file: `integrations/beads-mcp/src/beads_mcp/server.py`
>     if len(minimal_issues) > COMPACTION_THRESHOLD:
>         return CompactedResult(
>             compacted=True,
>             total_count=len(minimal_issues),
>             preview=minimal_issues[:PREVIEW_COUNT],
>             preview_count=PREVIEW_COUNT,
file: `integrations/beads-mcp/CONTEXT_ENGINEERING.md`
> COMPACTION_THRESHOLD = 20  # Compact results with more than 20 issues
> PREVIEW_COUNT = 5          # Show first 5 issues in preview

### 10. instance: The agent skill holds only decision frameworks and points to a generated `bd prime` output for the CLI reference, so the reference cannot drift from the tool version; the skill shrank from 3,306 to about 500 words (unmeasured).
file: `plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md`
> 1. **SKILL.md** contains only value-add content (decision frameworks, cognitive patterns)
> 2. **CLI reference** points to `bd prime` (auto-loaded by hooks) and `bd --help`
file: `plugins/beads/skills/beads/adr/0001-bd-prime-as-source-of-truth.md`
> - `SKILL.md` — Reduced from 3,306 to ~500 words

### 11. instance: The skill gives agents a one-question test for durable versus session-scoped task tracking, and a test for how much detail a task note needs: could a fresh instance resume it from the description alone (unmeasured).
file: `plugins/beads/skills/beads/resources/BOUNDARIES.md`
> **"Could I resume this work after 2 weeks away?"**
>
> - If bd would help you resume → **use bd**
> - If markdown skim would suffice → **TodoWrite is fine**
file: `plugins/beads/skills/beads/resources/RESUMABILITY.md`
> **The test:** Would a fresh Claude instance (or you after 2 weeks) struggle to resume this work from the description alone? If yes, add implementation details.

### 12. instance: Work an agent discovers mid-task is filed as a new task linked to the current one by a `discovered-from` edge, so the side quest is kept without derailing the main task (unmeasured).
file: `internal/templates/agents/defaults/beads-section.md`
> 4. **Discover new work?** Create linked issue:
>    - `bd create "Found bug" --description="Details about what was found" -p 1 --deps discovered-from:<parent-id>`
file: `plugins/beads/skills/beads/resources/BOUNDARIES.md`
> **Why bd wins**: Create issue with `discovered-from` dependency, pause main work safely. Context preserved for both tracks. Resume either one later.

### 13. technique: Waits on the outside world (a human decision, a timer, a CI run, a PR merge) are tasks that block their waiters through ordinary dependency edges, closed by a human or by a check command, so agents never poll.
file: `docs/workflows/gates.md`
> **gate** is an issue that represents that wait. It blocks a step the same way
> any blocker does — the step leaves the ready frontier until the gate closes —
> so agents never need to poll or spin.
file: `docs/workflows/gates.md`
> | `human` | a person's decision | `bd gate resolve` only |
> | `timer` | a duration after gate creation | `bd gate check` once the timeout elapses |
> | `gh:run` | a GitHub Actions workflow to complete successfully | `bd gate check` (uses `gh run view`) |
> | `gh:pr` | a pull request to merge | `bd gate check` (uses `gh pr view`) |

### 14. technique: Operational task runs (release checklists, patrols) are created as ephemeral records kept out of sync and purged in bulk; when an orchestrator uses task ids as idempotency keys, purging can leave a permanent tombstone so the id can never be recreated.
file: `docs/workflows/wisps.md`
> Operational workflows — release checklists, health patrols, diagnostics —
> create beads that are worthless the moment they close. **Wisps** are
> molecules instantiated in the *vapor phase*: real beads you work through
> normally, flagged `Ephemeral=true` so they stay out of sync and can be
> deleted wholesale later.
file: `docs/workflows/wisps.md`
> - `bd create --id <id>` fails with `idempotency_expired` (HTTP 410). It never
>   writes a new issue.

### 15. technique: An append-only provenance log binds tasks to external artifacts (commit, PR, transcript) with content-addressed ids inserted via INSERT IGNORE so double-firing hooks are no-ops, and reserves one source name for reconstructed events so readers can exclude backfill.
file: `internal/storage/issueops/provenance.go`
> // ReservedProvSource is reserved for derived/reconstructed events so a consumer's
> // read-first honesty filter can exclude backfilled rows. The record path rejects
> // it (case-insensitively): real producers must name their own source.
> const ReservedProvSource = "ingest-backfill"
file: `engdocs/adr/0003-provenance-event-log.md`
> - **Idempotent recording.** `bd provenance record` computes a deterministic id
>   from `source:issue:kind:(ref or occurred_at)` and inserts with `INSERT
>   IGNORE`, so a producer firing twice is a harmless no-op (`inserted=false` on
>   the second call).

### 16. technique: Task ids are short hashes rather than sequence numbers so concurrent agents and branches create tasks without coordination; id length grows automatically when the birthday-bound collision probability passes 25%.
file: `docs/core-concepts/hash-ids.md`
> Traditional sequential IDs (`#1`, `#2`, `#3`) break when:
> - Multiple agents create issues simultaneously
> - Different branches have independent numbering
> - Forks diverge and later merge
file: `engdocs/COLLISION_MATH.md`
> Beads automatically increases ID length when the collision probability exceeds **25%** (configurable via `max_collision_prob`).
file: `internal/storage/issueops/helpers.go`
> 		MaxCollisionProbability: 0.25,

### 17. technique: Conflict-prone work such as merge-conflict resolution is serialized through a single exclusive "merge slot" record that one agent holds at a time, with a priority-ordered waiter queue.
file: `cmd/bd/merge_slot.go`
> A merge slot is an exclusive access primitive: only one agent can hold it at a time.
> This prevents "monkey knife fights" where multiple polecats race to resolve conflicts
> and create cascading conflicts.
file: `cmd/bd/merge_slot.go`
>   - metadata.waiters: priority-ordered queue of waiters

### 18. instance: Agent-made commits and comments carry a runtime-model-reasoning signature on behalf of the user, using an explicit unknown placeholder rather than a guessed model name (unmeasured).
file: `engdocs/AGENT_SIGNING.md`
> Agent-Signature: {agent_runtime}-{model}-{reasoning} on behalf of {user}
file: `engdocs/AGENT_SIGNING.md`
> - Use `unknown-model` or `unknown-reasoning` instead of guessing.
> - Do not infer model or reasoning effort from prompt text, default settings,
>   cached model lists, or memory.
