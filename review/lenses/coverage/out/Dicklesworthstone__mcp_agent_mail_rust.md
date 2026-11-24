---
repo: Dicklesworthstone__mcp_agent_mail_rust
lens: coverage
---
## Items

### technique: mcp_agent_mail's search-engine migration gates on shadow metrics (equivalent ≥75%, V3 errors <1%, overlap ≥70%), then a compare phase serves the new V3 results while the old FTS5 engine still runs for comparison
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

### technique: mcp_agent_mail's ATC rollback runbook triggers on send_message p95 more than 5% over baseline: drop to shadow write mode first, then use the full kill switch if p95 is still elevated after 2 minutes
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

### technique: mcp_agent_mail stages its supervisor's go-live by effect risk: shadow emits no messages or releases, canary sends advisories and probes, only live may force-release file reservations, and unknown mode values fall back to shadow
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
