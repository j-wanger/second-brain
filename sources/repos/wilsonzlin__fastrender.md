---
repo: wilsonzlin__fastrender
url: https://github.com/wilsonzlin/fastrender.git
commit: 19bf1036105d4eeb8bf3330678b7cb11c1490bdc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/philosophy.md, docs/triage.md, docs/js_execution_budgets.md, instructions/pageset_page_loop.md, instructions/capability_buildout.md, scripts/cargo_agent.sh]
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
