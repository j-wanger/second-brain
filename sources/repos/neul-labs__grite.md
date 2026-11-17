---
repo: neul-labs__grite
url: https://github.com/neul-labs/grite
commit: 33afee09adda9e7e5be464e846bca800da56212c
studied: 2026-11-16
files_read: [README.md, docs/agent-playbook.md, .claude/skills/grite.md, crates/libgrite-cli/src/agents_md.rs, crates/libgrite-cli/src/init.rs, crates/libgrite-core/src/lock.rs, crates/libgrite-core/src/projection.rs, crates/libgrite-core/src/store/mod.rs, crates/grite-bench/src/bench/scenario.rs, crates/grite-bench/src/bench/agent.rs]
---
A repo-local issue tracker that stores issues as an append-only event log in git refs, pitched as shared persistent task memory and coordination for multiple coding agents. The README's performance table gives no benchmark setup, and the bench crate (simulated agents with a weighted operation mix) reports no results, so no findings are recorded.

## Items

### 1. technique: Tool installs its own agent instructions: init appends a fixed usage section to the repo's AGENTS.md, or creates the file, and skips the write when a "## Grite" heading is already present.
file: `crates/libgrite-cli/src/init.rs`
> let agents_md_path = repo_root.join("AGENTS.md");
file: `crates/libgrite-cli/src/init.rs`
>         if content.contains("## Grite") {
file: `crates/libgrite-cli/src/agents_md.rs`
> This repository uses **Grite** as the canonical task and memory system. **Always use grite commands** (not git) for task/issue tracking.

### 2. technique: Multi-agent coordination by advisory lease locks: TTL expiry, namespaced resources (repo conflicts with everything, path locks with overlapping paths, issue locks with the same issue), and a write policy whose default only warns.
file: `crates/libgrite-core/src/lock.rs`
> //! Locks are optional and designed for coordination, not enforcement.
file: `crates/libgrite-core/src/lock.rs`
>         match (self_ns, other_ns) {
>             // Repo-wide lock conflicts with everything
>             (Some("repo"), _) => true,
>             (_, Some("repo")) => true,
file: `crates/libgrite-core/src/lock.rs`
>     /// Warn on conflicts but continue (default)
>     #[default]
>     Warn,
file: `docs/agent-playbook.md`
> If a lock is unavailable, pick another issue or coordinate in comments.

### 3. technique: Shared agent state as an event log projected per field: title, body and state are last-writer-wins on a (timestamp, actor, event id) version; comments are append-only; labels are set inserts/removes; rebuild sorts all events deterministically before replay.
file: `crates/libgrite-core/src/projection.rs`
>             EventKind::IssueUpdated { title, body } => {
>                 // LWW for title
>                 if let Some(new_title) = title {
>                     if new_version.is_newer_than(&self.title_version) {
file: `crates/libgrite-core/src/projection.rs`
>             EventKind::CommentAdded { body } => {
>                 // Append-only
file: `crates/libgrite-core/src/store/mod.rs`
>         // Sort events by (issue_id, ts, actor, event_id) for deterministic ordering
Note: the README claims "commutative-set semantics", but label add/remove is a plain insert/remove applied in replay order, so the outcome of a concurrent add and remove depends on the sort order, not on a true add-wins/remove-wins set.

### 4. instance: Session protocol for agents written as instructions: pull state and list open work at startup, take exactly one issue, post a plan comment before coding, checkpoint comments after milestones, verification notes before closing. (unmeasured)
file: `docs/agent-playbook.md`
> Select exactly one issue at a time.
file: `docs/agent-playbook.md`
> Before coding, post a plan comment:
>
> ```
> Intended changes: <files/modules>
> Tests: <commands>
> Rollback: <strategy>
> ```
file: `docs/agent-playbook.md`
> - Post verification notes (commands + expected output)

### 5. instance: Cross-session agent memory stored as ordinary tracker items tagged with a "memory" label, retrieved by label query rather than by semantic search. (unmeasured)
file: `crates/libgrite-cli/src/agents_md.rs`
> - **"What do I know about X?"** -> `grite issue list --label memory`
file: `crates/libgrite-cli/src/agents_md.rs`
> grite issue create --title "[Memory] Topic" --body "What you learned..." --label memory --json

### 6. instance: Agents sharing one .git directory must each get a separate local database and actor identity so concurrent processes do not share state. (unmeasured)
file: `docs/agent-playbook.md`
> If multiple agents share the same `.git` directory, each agent must use a separate data directory. Set `GRITE_HOME`, `--data-dir`, or `--actor <id>` so the local DB is not shared between processes.
