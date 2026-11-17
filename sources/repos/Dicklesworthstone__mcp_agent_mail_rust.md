---
repo: Dicklesworthstone__mcp_agent_mail_rust
url: https://github.com/Dicklesworthstone/mcp_agent_mail_rust
commit: 117a56b486b525d1a20b90a859806f7e21a3cdc5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, VISION.md, docs/AGENT_HEALTH_SCORING.md, docs/SPEC-atc-core-contract.md, crates/mcp-agent-mail-tools/src/messaging.rs, crates/mcp-agent-mail-tools/src/reservations.rs, crates/mcp-agent-mail-core/src/agent_health.rs, crates/mcp-agent-mail-storage/src/lib.rs]
---
An MCP server (Rust rewrite of a Python original) that lets several coding agents working in the same repo or across repos coordinate: they register short-lived identities, send threaded mail to each other, and take advisory leases on files, with SQLite for live state and a Git archive as the audit record.

## Items

### 1. idea: Coordinate multiple agents with addressed, threaded messages rather than a shared chat or broadcast; agents given broadcast overuse it, and reply-all-style traffic wastes every agent's context.
file: `README.md`
> **No "broadcast to all" mode.** Given the option, many agents will overuse broadcast-style messaging. That is the equivalent of default reply-all in email: lots of irrelevant noise and wasted context.
file: `README.md`
> **Mail metaphor, not chat.** Agents send discrete messages with subjects, recipients, and thread IDs. Work coordination is structured communication with clear intent, not a firehose. Imagine if your email system at work defaulted to reply-all every time; that's what chat-based coordination does, and it burns context fast.

### 2. technique: The send_message tool keeps a broadcast parameter only for schema compatibility and rejects broadcast=true with an error telling the agent to address recipients explicitly.
file: `crates/mcp-agent-mail-tools/src/messaging.rs`
>     legacy_tool_error(
>         "BROADCAST_DISABLED",
>         "broadcast=true is intentionally unsupported to prevent agent spam. Address agents explicitly and omit the broadcast flag.",
>         true,
>         data,
>     )

### 3. technique: Advisory file leases instead of locks: agents reserve path globs with a TTL (minimum 60 seconds); overlapping exclusive reservations are reported as conflicts, not waited on; a git pre-commit hook blocks commits touching files another agent holds.
file: `crates/mcp-agent-mail-tools/src/reservations.rs`
>     description = "Request advisory file reservations (leases) on project-relative paths/globs.\n\nSemantics\n---------\n- Conflicts are reported if an overlapping active exclusive reservation exists held by another agent
file: `README.md`
> **Advisory file reservations instead of hard locks.** For this problem, advisory reservations fit better than hard locks. Agents can temporarily claim files while they work, reservations expire automatically, and stale claims can be reclaimed. That makes the system robust to crashed or reset agents; hard locks would not.
file: `README.md`
> The pre-commit guard (`mcp-agent-mail-guard`) installs as a Git hook and blocks commits that touch files reserved by other agents. Reservations are advisory, TTL-based, and support glob patterns.
file: `crates/mcp-agent-mail-tools/src/reservations.rs`
> - TTL must be >= 60 seconds (enforced by the server settings/policy)

### 4. idea: Design multi-agent systems for agent death: identities last for a task and can vanish, with no coordinator agent whose loss takes down the rest.
file: `README.md`
> **Resilient to agent death.** Agents die all the time: context windows overflow, sessions crash, memory gets wiped. Any agent can vanish without breaking the system. No ringleader agents, no single points of failure. Semi-persistent identities exist for coordination but don't create hard dependencies.

### 5. technique: Tool descriptions are written as structured manuals: semantics, parameters, edge cases, a Do/Don't list and JSON examples, including how to discover valid argument values (agent names via a resource).
file: `crates/mcp-agent-mail-tools/src/reservations.rs`
> Do / Don't\n----------\nDo:\n- Reserve files before starting edits to signal intent to other agents.\n- Use specific, minimal patterns (e.g., `app/api/*.py`) instead of broad globs.\n- Set a realistic TTL and renew with `renew_file_reservations` if you need more time.\n\nDon't:\n- Reserve the entire repository or very broad patterns (e.g., `**/*`) unless absolutely necessary.
file: `crates/mcp-agent-mail-tools/src/messaging.rs`
> To discover available agent names for recipients, use: resource://agents/{project_key}\nAgent names are NOT the same as program names or user names.

### 6. technique: Mutating tools accept an optional idempotency key so an agent can retry after a timeout: same key and arguments replay the original result without a second write; same key with different arguments returns a conflict error.
file: `crates/mcp-agent-mail-tools/src/messaging.rs`
> Optional client key that makes this send safe to retry after a timeout. A retry\n    with the same key and identical arguments replays the original result (same\n    message id) with \"idempotent_replay\": true and does NOT create a second message\n    or a second git-archive write. Reusing the key with different arguments returns\n    error type IDEMPOTENCY_KEY_CONFLICT.

### 7. technique: Per-agent health score for operators: weighted behaviour metrics (ack discipline 30%, reservation discipline 25%, contact policy, response time, recency 15% each); metrics with no evidence are dropped and the remaining weights renormalised rather than scored as zero.
file: `docs/AGENT_HEALTH_SCORING.md`
> | Ack discipline | 30% |
> | Reservation discipline | 25% |
> | Contact policy compliance | 15% |
> | Response time | 15% |
> | Activity recency | 15% |
file: `crates/mcp-agent-mail-core/src/agent_health.rs`
>     let observed_weight_bp = metrics
>         .iter()
>         .filter(|metric| metric.available)
>         .map(|metric| metric.weight_bp)
>         .sum::<u16>();

### 8. instance: Coordination traffic is kept out of agents' context: messages live in a per-project Git archive and are pulled on demand through read-only MCP resources and inbox tools. (unmeasured)
file: `README.md`
> - **Keeps communication off the token budget:** Messages stored in per-project Git archive, not consuming agent context windows

### 9. instance: Macro tools that bundle several calls (start session, prepare thread, reserve-work-release) are recommended for speed and for smaller models; granular tools for control. (unmeasured)
file: `README.md`
> - **Prefer macros when you want speed** or are on a smaller model: `macro_start_session`, `macro_prepare_thread`, `macro_file_reservation_cycle`, `macro_contact_handshake`

### 10. finding: Stress tests of the Rust rewrite: 30-agent message pipeline 150/150 success with p99 6.8s; 60 threads on a pool of 15 completed 600/600 with 0 timeouts; commit coalescer turned 100 writes into 11 commits (9.1x).
file: `README.md`
> | 30-agent message pipeline | PASS | 150/150 success, p99=6.8s, 0 errors |
file: `README.md`
> | Commit coalescer batching | PASS | 9.1x batching ratio (100 writes &rarr; 11 commits) |
file: `README.md`
> | Pool exhaustion (60 threads, pool=15) | PASS | 600/600 success, 0 timeouts, 24 ops/sec |
file: `README.md`
> The measurements below are retained results from the original stress campaign, not a passing verdict for the current release candidate or a guarantee for every workload
limits: retained results from the original stress campaign, not a verdict for the current release or every workload; heavy stress tests are marked #[ignore] and run explicitly.
