---
repo: wilsonzlin__fastrender
url: https://github.com/wilsonzlin/fastrender.git
commit: 19bf1036105d4eeb8bf3330678b7cb11c1490bdc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/philosophy.md, docs/triage.md, docs/js_execution_budgets.md, instructions/pageset_page_loop.md, instructions/capability_buildout.md, scripts/cargo_agent.sh, docs/resource-limits.md, docs/build_performance.md, docs/accuracy_workflow.md, docs/page_loop_tooling.md, instructions/browser_responsiveness.md, instructions/js_engine.md, instructions/js_dom.md, progress/pages/README.md, docs/test_architecture.md, scripts/ci_check_test_architecture.sh, scripts/check_no_conflict_markers.sh, scripts/revert_filemode_only_changes.sh, progress/test_cleanup_inventory.md, scripts/run_limited.sh, docs/notes/no-panics-lint.md, docs/notes/layout-timeouts-profiling.md, xtask/src/lint_no_panics.rs, xtask/src/lint_test_global_state.rs, xtask/src/pageset_triage.rs, xtask/src/page_loop_plan.rs, xtask/src/fixture_determinism.rs, xtask/src/update_pageset_guardrails_budgets.rs, tools/test_cargo_agent_xtask_no_stale_binary.sh, xtask/src/capability_map.rs, docs/capability_map.md, docs/ecma_rs_ownership.md, docs/debugging.md, docs/perf-logging.md, docs/cli.md, docs/running.md]
deepened: 2026-11-16
---
FastRender is a Rust browser rendering engine built as part of research into many parallel AI coding agents; the in-scope material is the agent operating manual (AGENTS.md, workstream instructions, philosophy and triage docs) and the build wrapper that keeps many concurrent agents from exhausting a shared host.

## Items

### 1. technique: Cargo wrapper for multi-agent hosts caps concurrent cargo commands with flock slots (about 1 per 48 hardware threads, clamped 1 to 8), splits -j across slots, enforces an RLIMIT_AS cap (default 64G), and skips slot acquisition when nested to avoid deadlock.
file: `scripts/cargo_agent.sh`
> # Avoid cargo stampedes: allow a few concurrent cargo commands, but not "one per agent".
> # Heuristic: ~1 concurrent cargo per 48 hw threads (clamped).
> slots=$(( nproc / 48 ))
> if [[ "${slots}" -lt 1 ]]; then slots=1; fi
> if [[ "${slots}" -gt 8 ]]; then slots=8; fi
file: `scripts/cargo_agent.sh`
> #   FASTR_CARGO_LIMIT_AS     Address-space cap forwarded to run_limited (default: 64G)
file: `scripts/cargo_agent.sh`
> # Detect when we are already running under a cargo_agent slot and skip slot acquisition in that
> # case. We still enforce the per-command RLIMIT_AS cap and optional `-j` throttling.

### 2. instance: Agents must run every command under hard external limits the code cannot bypass (timeout -k with SIGKILL, memory caps, scoped test runs), and a limit hit is a bug to investigate, not a limit to raise. (unmeasured)
file: `AGENTS.md`
> **Every command you run must have hard external limits that cannot be bypassed by the code being run:**
> - **Time limits**: `timeout -k` (not just `timeout` — the `-k` sends SIGKILL after a grace period because misbehaving code can ignore SIGTERM)
> - **Memory limits**: `run_limited.sh` / `prlimit` / cgroups (misbehaving code can't allocate its way out)
> - **Scope limits**: never run unbounded test suites or builds
>
> If a process exceeds limits, treat it as a bug to investigate — not a limit to raise.

### 3. instance: Parallel agent workstreams are partitioned by an explicit "owns / does NOT own" table in the shared agent instructions, so agents can work concurrently without overlapping. (unmeasured)
file: `AGENTS.md`
> Pick one workstream and follow its specific doc. Work can proceed **in parallel** across all workstreams.
file: `AGENTS.md`
> | Workstream | Owns | Does NOT own |
> |------------|------|--------------|
> | `capability_buildout` | CSS, layout algorithms, paint correctness | Page-specific fixes, browser UI |
> | `pageset_page_loop` | Fixing specific pages end-to-end | Generic capability work |

### 4. instance: Anti-drift rules for agents: a change counts only if it lands a capability, fix or stability gain with a regression; tooling, perf-only or docs-only work does not count, and "improving the harness" without changing behavior means stop. (unmeasured)
file: `AGENTS.md`
> ### What does NOT count (guard against drift)
>
> - **Tooling/infra-only work** unless immediately used to ship an accuracy/capability/stability win.
> - **Perf-only work** unless it fixes a timeout/loop or makes an accuracy fix feasible.
> - **Docs-only work** unless it removes confusion actively blocking fixes.
>
> If you find yourself "improving the harness" without changing renderer behavior, **stop and implement the missing behavior**.
file: `docs/philosophy.md`
> The pendulum swung from "perf focus" to "90/10 accuracy focus" because perf work was happening at the expense of accuracy.

### 5. instance: Planner/worker loop: a planner renders the whole page set, records per-page metrics, classifies failures by hotspot, and spawns tightly scoped workers split by failure class rather than by page; a worker is done only with a measurable delta. (unmeasured)
file: `docs/triage.md`
> 1. Fetch all pages (cache) using fetch_pages
> 2. Render all pages with hard timeout (5s) and panic containment
> 3. Record metrics per page (progress/pages/*.json)
> 4. Triage quickly, classify failures by hotspot
> 5. Spawn workers with tight scopes and measurable goals
file: `docs/triage.md`
> **Critical**: Do NOT assign "one worker per page" long-term. Pages overlap in root causes. **Split by failure class / hotspot**, not by page.
file: `docs/triage.md`
> **If you can't show a measurable delta, you are not done.** Stop, re-scope, or pick a different task.

### 6. instance: A committed, tool-written scoreboard (one JSON file per page with status, stage timings, hotspot, last good commit) makes multi-agent progress and regressions visible; agents must not hand-author it. (unmeasured)
file: `docs/triage.md`
> We track the pageset in-repo so progress/regressions are visible and undeniable.
file: `docs/triage.md`
> - **Don't hand-author these files.** They are written by tooling (`pageset_progress`).

### 7. instance: Agents are told that budgets are boundaries, not targets: do not meet a time budget by skipping work or degrading output, and "looks better" without artifacts is not evidence. (unmeasured)
file: `docs/philosophy.md`
> **Budgets are boundaries, not a strategy.** Do not "meet" the budget by skipping work, clamping away correctness, or degrading output. Meet the budget by fixing algorithms, data structures, and invariants.
file: `docs/philosophy.md`
> "Looks better" without artifacts is **not evidence**. For accuracy work, evidence should be:

### 8. finding: Agents have been stuck for 24+ hours on hanging tests, which is why every command gets external limits the spawned code cannot kill (SIGTERM then SIGKILL, kernel RLIMIT_AS, scoped runs).
file: `docs/resource-limits.md`
> **Assume any process you spawn can exhibit any of these behaviors.** This isn't paranoia — agents have been stuck for 24+ hours on hanging tests. Limits must be **external and unkillable by the code being limited**.
limits: anecdotal observation, no count of incidents or setup stated

### 9. instance: OS caps stop a runaway process but do not say why, so the project's own binaries add in-process per-stage memory and allocation budgets that abort with a structured error naming the pipeline stage. (unmeasured)
file: `docs/resource-limits.md`
> OS caps are blunt: they stop the process, but don’t tell us *why*. For FastRender CLIs, prefer:
>
> - **Hard wall-clock timeout** (already exists in `pageset_progress` and `render_pages`)
> - **Cooperative per-stage deadlines** (so timeouts are attributed to a stage)
> - **Bounded caches** (LRU with explicit byte/item caps)

### 10. technique: Performance budgets are a ratchet agents cannot quietly loosen: new budget = observed time x 1.30, capped at 120_000 ms, and any increase over a 0.10 fraction is refused unless --allow-budget-increase is passed.
file: `xtask/src/update_pageset_guardrails_budgets.rs`
> const DEFAULT_BUDGET_MULTIPLIER: f64 = 1.30;
> const DEFAULT_MAX_BUDGET_MS: u64 = 120_000;
> const DEFAULT_ROUND_TO_MS: u64 = 100;
> const DEFAULT_MAX_BUDGET_INCREASE_PERCENT: f64 = 0.10;
file: `xtask/src/update_pageset_guardrails_budgets.rs`
>       let max_allowed = old_budget_ms * (1.0 + max_increase_percent);
>       if !allow_increase && new_budget_ms > max_allowed + f64::EPSILON {

### 11. technique: Baseline-ratchet lints: the committed baseline counts existing violations per (path, kind, trimmed line text); CI fails only on new ones, and each report names the per-line allow marker. Used for panics/unwraps and for process-global state mutation in tests.
file: `xtask/src/lint_no_panics.rs`
>     match baseline.get_mut(&key) {
>       Some(remaining) if *remaining > 0 => {
>         *remaining -= 1;
>       }
>       _ => new_violations.push(violation),
>     }
file: `xtask/src/lint_test_global_state.rs`
> /// Fail CI if new process-global state mutations are introduced inside `tests/`.
> ///
> /// Integration tests are consolidated into a shared binary, so anything that mutates process-wide
> /// state (environment variables, current working directory, global Rayon pool, stage listeners)
> /// makes the suite flaky under parallel execution.

### 12. technique: To stop parallel agents stalling on build locks, the page-loop workflow builds its binaries once through the cargo wrapper, then runs the built executables directly under run_limited.sh instead of through `cargo run`.
file: `xtask/src/page_loop_plan.rs`
> //! Historically `page-loop` spawned renderer binaries via the Cargo wrapper
> //! (`bash scripts/cargo_agent.sh run --bin …`). That keeps Cargo holding the
> //! target-dir lock (and some global locks) for the entire duration of the render, which makes it
> //! easy for multi-agent hosts to stall when several workers run page-loop workflows at once.

### 13. technique: A regression test checks that the agent build wrapper fails fast and never runs a stale previously built binary when the build step fails, so agents cannot silently test old code.
file: `tools/test_cargo_agent_xtask_no_stale_binary.sh`
> # Regression test: `scripts/cargo_agent.sh xtask ...` must not execute an existing (stale)
> # `target/debug/xtask` binary when the `cargo build -p xtask --bin xtask` step fails.

### 14. technique: Repo invariants that past changes broke are enforced by CI scripts whose errors cite the rule doc and print a fix command; one exists because conflict markers once landed in source and broke compilation.
file: `scripts/check_no_conflict_markers.sh`
> # Guardrail: never commit unresolved merge conflict markers into Rust sources.
> #
> # Why this exists:
> # - `vendor/ecma-rs/vm-js/src/exec.rs` previously landed with `<<<<<<<` / `=======` / `>>>>>>>`
> #   markers and broke compilation.
file: `scripts/ci_check_test_architecture.sh`
>   echo "see: ${doc_ref}" >&2
>   echo "hint: delete the shim and include the module normally via mod.rs + tests/integration.rs" >&2

### 15. instance: A generated, prioritized capability backlog tells parallel agents to work breadth-first and spread across subsystems, not pile onto one hotspot file; it is not a coordination mechanism. (unmeasured)
file: `xtask/src/capability_map.rs`
>   out.push_str("- Breadth-first (BFS), not depth-first (DFS): keep a frontier across subsystems (HTML/CSS/style/layout/paint/text/resources) instead of going deep on niche features.\n");
>   out.push_str("- This is not a global coordination mechanism: if many agents are working, diversify across subsystems and avoid everyone piling onto the same hotspot file.\n");

### 16. instance: Against a reference implementation, raw pixel-diff rates are noisy (anti-aliasing, font rasterization), so the agent triage loop ranks pages by a perceptual SSIM distance and records the metric id and commit so scores from different metric versions are not compared. (unmeasured)
file: `docs/accuracy_workflow.md`
> `perceptual` is a SSIM-derived perceptual distance (currently a **windowed SSIM over downsampled
> luminance**), where `0.0` means identical. It is usually a better indicator of **visually
> meaningful** differences, so prefer it when prioritizing which pages are actually “broken”. The
> exact implementation can change over time; newer artifacts may include `perceptual_metric` and
> `computed_at_commit` to help interpret mixed historical values without requiring a repo-wide
> refresh.

### 17. instance: An agent-facing build guide prescribes the cheapest check that answers the question (type-check instead of full build, one named binary, scoped tests) because full builds on a 1.38M-line crate are slow. (unmeasured)
file: `docs/build_performance.md`
> **TL;DR for agents:**
> - Use `cargo check` for validation, not `cargo build`
> - Always use `--bin <name>` when building specific binaries
file: `docs/build_performance.md`
> The entire renderer lives in a single crate (`fastrender`) with **1.38 million lines** of Rust:
