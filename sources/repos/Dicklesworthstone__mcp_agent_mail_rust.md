---
repo: Dicklesworthstone__mcp_agent_mail_rust
url: https://github.com/Dicklesworthstone/mcp_agent_mail_rust
commit: 117a56b486b525d1a20b90a859806f7e21a3cdc5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, VISION.md, docs/AGENT_HEALTH_SCORING.md, docs/SPEC-atc-core-contract.md, crates/mcp-agent-mail-tools/src/messaging.rs, crates/mcp-agent-mail-tools/src/reservations.rs, crates/mcp-agent-mail-core/src/agent_health.rs, crates/mcp-agent-mail-storage/src/lib.rs, docs/ATC_POLICY_SIMULATION.md, docs/ADR-001-dual-mode-invariants.md, docs/ATC_HOT_PATH_WIRING.md, docs/reality-check_2026-04-18_findings.md, docs/archive/agent-session-notes/INTRODUCTION.md, docs/archive/agent-session-notes/CONTEXT_SETUP_LOG.md, crates/mcp-agent-mail-tools/tests/fixtures/llm/README.md, crates/mcp-agent-mail-server/src/atc.rs, crates/mcp-agent-mail-server/src/atc_engine.rs, crates/mcp-agent-mail-server/src/atc_delivery.rs, crates/mcp-agent-mail-server/src/atc_population_scope.rs, crates/mcp-agent-mail-server/src/atc_outcomes.rs, crates/mcp-agent-mail-server/src/atc_replay.rs, crates/mcp-agent-mail-core/src/atc_admissibility.rs, crates/mcp-agent-mail-core/src/atc_contamination.rs, crates/mcp-agent-mail-core/src/atc_labeling.rs, crates/mcp-agent-mail-core/src/atc_effect_semantics.rs, crates/mcp-agent-mail-core/src/atc_user_surfaces.rs, crates/mcp-agent-mail-tools/src/llm.rs, crates/mcp-agent-mail-tools/src/contacts.rs, crates/mcp-agent-mail-tools/src/macros.rs, crates/mcp-agent-mail-tools/src/session_identity.rs, crates/mcp-agent-mail-tools/src/degraded_intents.rs, crates/mcp-agent-mail-tools/src/proof_gate.rs, crates/mcp-agent-mail-cli/src/lib.rs]
deepened: 2026-11-16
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

### 11. technique: A built-in supervisor ("ATC") chooses interventions on other agents by expected-loss minimisation over a posterior on their state; for liveness, releasing a live agent's file reservations costs 100 versus 1 for a dead one, and each decision logs the runner-up action's loss.
file: `crates/mcp-agent-mail-server/src/atc_engine.rs`
> //! The ATC is a built-in agent that monitors mail traffic, file reservations,
> //! and agent activity, then proactively intervenes to prevent coordination
> //! failures.  It uses expected-loss decision theory (not hardcoded rules) for
> //! every action, with a full evidence ledger for auditability.
file: `crates/mcp-agent-mail-server/src/atc_engine.rs`
>             (
>                 LivenessAction::ReleaseReservations,
>                 LivenessState::Alive,
>                 100.0,
>             ),
file: `crates/mcp-agent-mail-server/src/atc_engine.rs`
>             (
>                 LivenessAction::ReleaseReservations,
>                 LivenessState::Dead,
>                 1.0,
>             ),
file: `crates/mcp-agent-mail-server/src/atc_engine.rs`
>     /// `runner_up_loss` is the expected loss of the next-best action — useful
>     /// for the evidence ledger ("how close was this decision?").

### 12. technique: The supervisor's routine liveness checks are kept out of agents' mailboxes; only actionable conflict notices pass a bounded delivery budget, so monitoring never becomes context noise for the monitored agents.
file: `crates/mcp-agent-mail-server/src/atc_delivery.rs`
> //! Routine liveness checks are NOT messages. A timer, restart, newer activity
> //! epoch, or explicit Live executor mode must not turn them into durable
> //! `messages`, `message_recipients`, contact requests, or archive work (GH264).
file: `crates/mcp-agent-mail-server/src/atc_delivery.rs`
> //! Only actionable conflict notifications use this delivery budget/cache.

### 13. technique: Missing evidence never licenses a destructive action: an agent absent from a bounded roster snapshot is not treated as dead, and evidence lost to buffer pressure makes an outcome inconclusive rather than successful.
file: `crates/mcp-agent-mail-server/src/atc_population_scope.rs`
> //! authority to act. The installed population is a bounded observation, not an
> //! exhaustive census: absence (including truncation by the population limit)
> //! withholds automation; it never means the agent died or should be deleted.
file: `crates/mcp-agent-mail-server/src/atc_outcomes.rs`
> //! A monotonic timestamp floor excludes that history from both views. Losing
> //! evidence therefore makes an experience inconclusive, never successful.

### 14. technique: Supervisor actions are risk-tiered: advisories may be explored on 10% of ticks, probes 5%, reservation release never; adapted actions roll back to the incumbent policy on a regret, calibration, regime or contamination trigger (core-crate library; no server call site found).
file: `crates/mcp-agent-mail-core/src/atc_admissibility.rs`
>     pub const fn exploration_budget_fraction(self) -> f64 {
>         match self {
>             Self::LowRisk => 0.10,    // 10% of ticks
>             Self::MediumRisk => 0.05, // 5% conditionally
>             Self::HighRisk => 0.0,    // never explore
>         }
>     }
file: `crates/mcp-agent-mail-core/src/atc_admissibility.rs`
> //! Rollback to incumbent policy is triggered by ANY of:
> //! - Cumulative regret exceeds 2× baseline over 100-decision window
> //! - Safe mode entry (calibration failure)
> //! - Regime change detection (CUSUM)
> //! - Evidence contamination exceeds 30% of recent observations

### 15. technique: A supervisor that learns from agent behaviour treats agents as possibly strategic: spoofed keep-alives and acks without activity are contamination signals; one agent may supply at most 20% of a stratum's evidence weight, and over 10 events a minute is downweighted (core-crate library; no server call site found).
file: `crates/mcp-agent-mail-core/src/atc_contamination.rs`
> //! | Spoofed liveness              | Agent sends keep-alive with no real work   |
> //! | Performative acknowledgements | Ack without corresponding activity         |
file: `crates/mcp-agent-mail-core/src/atc_contamination.rs`
> //! - **Per-agent influence cap**: No single agent contributes >20% of
> //!   a stratum's total evidence weight.
> //! - **Per-trace deduplication**: Same trace_id counted only once.
> //! - **Burst detection**: Rapid event sequences (>10 events/minute from
> //!   one agent) trigger automatic downweighting.
file: `crates/mcp-agent-mail-core/src/atc_contamination.rs`
> pub const MAX_AGENT_INFLUENCE_FRACTION: f64 = 0.20;

### 16. technique: Outcome labels for a supervisor's interventions come from execution results, not intent, and are censored rather than guessed when attribution is ambiguous (overlapping interventions, the agent recovering on its own); a release succeeded only if the released agent was in fact dead.
file: `crates/mcp-agent-mail-core/src/atc_labeling.rs`
> //! 1. **Execution truth, not intent**: Labels consume actual execution results
> //!    and delayed evidence, not what ATC intended to do.
file: `crates/mcp-agent-mail-core/src/atc_labeling.rs`
> //! 3. **Censoring over false precision**: When attribution is ambiguous
> //!    (overlapping interventions, exogenous recovery, concurrent operator
> //!    changes), the automaton censors rather than inventing a confident label.
file: `crates/mcp-agent-mail-core/src/atc_labeling.rs`
> //! | Release            | Released agent was dead  | Released agent was alive  |

### 17. technique: Interventions escalate advisory, then probe, then release, with cooldowns and suppression of repeats; the high-risk release is never repeated per agent per regime and needs several independent evidence sources (core-crate library; no server call site found).
file: `crates/mcp-agent-mail-core/src/atc_effect_semantics.rs`
> //!  │  High-Risk Intervention                                  │
> //!  │  - reservation_release                                   │
> //!  │  - No repetition (per-agent per-regime)                 │
> //!  │  - Requires multiple independent evidence sources       │
file: `crates/mcp-agent-mail-core/src/atc_effect_semantics.rs`
> //!  advisory → probe → release

### 18. technique: A proposed supervisor policy is replayed read-only against historical decision records before promotion, reporting same versus different actions and loss deltas without fabricating counterfactual outcomes.
file: `docs/ATC_POLICY_SIMULATION.md`
> 4. Reports which decisions would keep the same action, which would change, and
>    which stratums move the most.
file: `docs/ATC_POLICY_SIMULATION.md`
> - Counterfactual outcomes are not fabricated. The report carries observed
>   outcome labels and actual loss when the original row recorded them.
file: `crates/mcp-agent-mail-cli/src/lib.rs`
>     let conn = source.open_read_only("ATC simulate snapshot")?;

### 19. technique: The supervisor is tested on a deterministic synthetic scenario corpus (silent agent, flaky agent, false probe, spoofed liveness, drift, restart) replayed without live LLMs, wall-clock reads or randomness.
file: `crates/mcp-agent-mail-server/src/atc_replay.rs`
> //! This module defines a comprehensive corpus of ATC-relevant scenarios that
> //! can be replayed deterministically without live LLMs or nondeterministic
> //! external services.  Every scenario has:
file: `crates/mcp-agent-mail-server/src/atc_replay.rs`
>     /// Spoofed-liveness: rapid artificial activity signals.
>     SpoofedLiveness,

### 20. instance: Supervisor learning signals are written as a side channel on tool dispatch (send creates an experience row, ack or read resolves it) and never change a tool's result; a shadow mode emits metrics without writing. (unmeasured)
file: `docs/ATC_HOT_PATH_WIRING.md`
> These are side-channel observations only: tool success is not coupled to ATC persistence.
file: `docs/ATC_HOT_PATH_WIRING.md`
> In `shadow` mode, seams emit tracing and shadow metrics only; they do not mutate ATC rows.

### 21. technique: Opt-in session-bound identity lets an MCP session act as agents it created without a registration token in the model-visible transcript, and refuses acting as another agent of the project without that agent's token.
file: `crates/mcp-agent-mail-tools/src/session_identity.rs`
> //! With `MESSAGING_SESSION_IDENTITY` on, an MCP session remembers the agent
> //! identities it established, so it can act as them without a registration
> //! token in the model-visible transcript.
file: `crates/mcp-agent-mail-tools/src/session_identity.rs`
> //!   or releasing files as any other agent of that project is refused with
> //!   `SESSION_IDENTITY_MISMATCH` unless the call presents that agent's
> //!   registration token.

### 22. technique: Thread summaries for agents are a heuristic summary refined by an LLM on bounded input (15 messages, 800 chars each, 8 threads for digests); heuristic TODO/action items are kept after the LLM's key points, capped at 10.
file: `crates/mcp-agent-mail-tools/src/llm.rs`
> pub const MAX_MESSAGES_FOR_LLM: usize = 15;
file: `crates/mcp-agent-mail-tools/src/llm.rs`
> pub const MESSAGE_TRUNCATION_CHARS: usize = 800;
file: `crates/mcp-agent-mail-tools/src/llm.rs`
> pub const MAX_THREADS_FOR_CONTEXT: usize = 8;
file: `crates/mcp-agent-mail-tools/src/llm.rs`
> /// - For `key_points`: keep heuristic items containing action keywords,
> ///   append them after LLM `key_points`, deduplicate, cap at 10.

### 23. technique: Each agent sets a contact policy (open, auto, contacts_only, block_all) that gates who may message it; other agents must request contact first, giving agents control over what enters their inbox.
file: `crates/mcp-agent-mail-tools/src/contacts.rs`
> pub const VALID_CONTACT_POLICIES: &[&str] = &["open", "auto", "contacts_only", "block_all"];
file: `crates/mcp-agent-mail-tools/src/contacts.rs`
> //! - `request_contact`: Request permission to message another agent

### 24. finding: Running the agent supervisor (ATC) on the send-message path cost +0.17% p95 in shadow mode and +4.02% p95 live versus no supervisor (205.78ms baseline), inside a 5% overhead gate.
file: `benches/BUDGETS.md`
> | `mail_send_no_atc` | `205.78ms` | `189.28ms` | `213.61ms` | `+0.00%` | `205.78ms` |
> | `mail_send_atc_shadow` | `206.13ms` | `200.13ms` | `286.77ms` | `+0.17%` | `216.07ms` |
> | `mail_send_atc_live` | `214.05ms` | `197.38ms` | `291.76ms` | `+4.02%` | `216.07ms` |
file: `benches/BUDGETS.md`
> variants and enforces that `shadow` and `live` stay within `5%` p95 overhead of
> `mail_send_no_atc`.
limits: "Initial checked-in capture (`2026-04-18`)", one host; p99 rose more (213.61ms to 286.77/291.76ms) than p95; the doc's 2026-08-18 era note says 2026-02 operational baselines do not reproduce on current gate hardware.

### 25. technique: mcp_agent_mail's search-engine migration gates on shadow metrics (equivalent ≥75%, V3 errors <1%, overlap ≥70%), then a compare phase serves the new V3 results while the old FTS5 engine still runs for comparison
file: `docs/RUNBOOK-search-v3-migration.md`
> ### 2.4 Validation Checkpoint 2: Shadow Metrics Pass
>
> **Quality Gates (must all pass):**
>
> | Metric | Threshold | Rationale |
> |--------|-----------|-----------|
> | `equivalent_pct` | ≥75% | Most queries should produce equivalent results |
> | `v3_error_pct` | <1% | V3 path must be stable |
> | `avg_overlap_pct` | ≥70% | Result sets should substantially overlap |
> | `avg_latency_delta_ms` | <100 | V3 should not be dramatically slower |
file: `docs/RUNBOOK-search-v3-migration.md`
> ### 3.1 Switch to Compare Mode
>
> ```bash
> # Shadow compare: run both, return V3 results, log divergence warnings
> export AM_SEARCH_ENGINE=lexical
> export AM_SEARCH_SHADOW_MODE=compare
> ```
>
> Restart server. Users now receive V3 results, but FTS5 still runs for comparison.
decision: improving-the-harness/6 (mechanism): Carries out shadow, then promotion on live numbers, then cutover with a way back. Adds an in-between stage that serves new results while the old path keeps running for comparison.

### 26. technique: mcp_agent_mail's ATC rollback runbook triggers on send_message p95 more than 5% over baseline: drop to shadow write mode first, then use the full kill switch if p95 is still elevated after 2 minutes
file: `docs/RUNBOOK-atc-rollback.md`
> ## Scenario 2: Performance Regression — send_message Latency Above Budget
>
> ### Detection
>
> - `atc.insert_experience` span p95 latency exceeds 500 microseconds
> - `send_message` tool p95 exceeds 5% over baseline (check via
>   `am robot metrics --format toon` or TUI Metrics screen)
> - Users or agents report sluggish message delivery
>
> ### Rollback procedure
>
> ```bash
> # Step 1: Try shadow mode first (lighter weight, preserves trace data)
> export AM_ATC_WRITE_MODE=shadow
> # Restart the server or set via runtime config
>
> # Step 2: Verify latency returns to baseline
> am robot metrics --format toon | grep send_message
> # If p95 is still elevated after 2 minutes in shadow mode:
>
> # Step 3: Full kill switch
decision: improving-the-harness/6 (mechanism): A guard metric with a numeric trigger and a rollback path. Shadow serves as a partial rollback step before full disable.

### 27. technique: mcp_agent_mail stages its supervisor's go-live by effect risk: shadow emits no messages or releases, canary sends advisories and probes, only live may force-release file reservations, and unknown mode values fall back to shadow
file: `crates/mcp-agent-mail-core/src/config.rs`
>     /// Parse a mode name. Unknown or empty values fall back to `Shadow`:
>     /// ATC observation stays active, but no durable messages or reservation
>     /// releases are emitted. Requiring an explicit Live/Canary opt-in prevents
>     /// a fresh install with the default write mode Off from turning passive
>     /// liveness sampling into an unbounded mailbox-writing workload.
file: `crates/mcp-agent-mail-core/src/config.rs`
>     /// Whether advisory messages are actually sent.
>     #[must_use]
>     pub const fn executes_advisories(self) -> bool {
>         matches!(self, Self::Canary | Self::Live)
>     }
>
>     /// Whether liveness probe messages are actually sent.
>     #[must_use]
>     pub const fn executes_probes(self) -> bool {
>         matches!(self, Self::Canary | Self::Live)
>     }
>
>     /// Whether file reservations may be force-released.
>     #[must_use]
>     pub const fn executes_releases(self) -> bool {
>         matches!(self, Self::Live)
>     }
decision: improving-the-harness/6 (mechanism): Adds a canary stage between shadow and active that lets only the low-risk effects act. Fails closed to shadow.
