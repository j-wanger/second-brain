---
repo: kirodotdev__KiroCrew
lens: coverage
---
## Items

### finding: KiroCrew's lesson-recall golden set (40 rules, 30 requests) splits queries into failure-targeted classes; vector recall_any@3 was 0.967 against 0.800 on words alone, a gap almost all in the paraphrase class (0.833 against 0.167)
file: `docs/system-specs/modules/memory-skills-hooks.md`
> **Lesson ranking has a labelled recall set.** `kirocrew bench lesson-recall` writes a frozen golden set (`src/kiro_crew/eval/bench/data/lesson_golden_v1.json`: 40 hand-authored rules, 30 requests, each labelled with the rules it needs) into a throwaway `VectorMemoryStore` through `write_lesson`, ranks every rule for each request with `rank_lessons` (the query vector from `startup_lesson_query`, which embeds the request as explicit recall does), and reports recall@k, MRR@k and nDCG@k per query class: `distinctive_term`, `paraphrase` (no word shared with the rule), `common_word_trap` (the request's common words favour other rules), `long_request` (a first message of a few sentences, two gold rules each) and `short_request`. A rule the store's dedup merges or supersedes is refused by name rather than scored as a miss, and a vector run refuses a rule stored without a vector or a request that was not embedded, so a hybrid number never carries keyword-only rows. The default toy embedder and `--no-embeddings` are plumbing checks; `--real-embedder` is the semantic run. Measured with `qwen3-embedding:0.6b`: recall_any@3 is 0.967 with a vector and 0.800 on words alone, and the gap is the paraphrase class (0.833 against 0.167).
limits: Hand-authored set of 30 requests; one embedding model (qwen3-embedding:0.6b); single run, no intervals; classes per-query sizes not stated here.
decision: evaluation/8 (supports): Inputs built over failure-targeted dimensions (paraphrase, common-word trap) exposed where the gap lay, which a pooled score would have blurred.

### finding: Kiro Crew measured Node/V8 MCP helpers reserving about 2 GB virtual memory for 4 idle worker threads and 3.4 GB for 8, so even a 4 GB address-space cap killed normal MCP-heavy sessions; it caps resident memory by cgroup instead
file: `docs/architecture/resource-protection.md`
> - **`RLIMIT_AS = 0` (disabled).** It caps **virtual** address space, not resident memory,
>   and Node/V8 (kiro-cli, every npm MCP server) reserves huge virtual mappings far exceeding
>   real use (roughly 2 GB VSZ measured for 4 idle worker threads, 3.4 GB for 8, and
>   `fetch()` cannot allocate its Wasm parser under 5 GB), so even a generous 4 GB cap
>   `SIGKILL`s normal MCP-heavy sessions with spurious ENOMEM. A GraalVM native image
>   reserves its heap range at startup and fails to create its isolate under such a cap (one
>   CLI was measured failing at 16 GB and starting at 64 GB). cgroup v2 `memory.max` is the
>   correct RSS ceiling; `RLIMIT_AS` is left as an opt-in escape hatch for non-Node fleets,
limits: Rough single measurements, no runs or platforms stated beyond Node/V8 and one GraalVM CLI.
decision: harness-engineering/11 (condition): How to cap a helper's footprint: a virtual-memory limit kills healthy Node-based helpers, so the cap must be on resident memory.

### technique: Kiro Crew puts every agent-influenced spawn tree in its own cgroup scope and all of them under one slice capped at 80% of host RAM, so many scopes at 65% each cannot jointly exceed the host
file: `docs/architecture/resource-protection.md`
> | cgroup v2 slice (aggregate across concurrent spawns) | `sandbox_slice.py` (`ensure_agents_slice_limits`), applied at gateway startup | ALL concurrent agent scopes together (they are siblings under `kirocrew-agents.slice`) | `memory.max=80% of host RAM` (`MemoryMax`, `MemorySwapMax=0`) plus `pids.max=32768` (`TasksMax`) on the slice, via `systemctl --user set-property --runtime`; overridable via `resource_limits.max_total_memory_mb` / `max_total_processes`. A pod (`KIROCREW_POD`) writes these on its own per-instance child slice instead, and on the parent fills only a property systemd shows as `infinity`, so it never replaces a value the host's gateway set | Yes — cgroup v2 bounds a descendant by the **minimum** effective limit of itself and all ancestors, so N scopes at 65% each can no longer jointly exceed the slice ceiling | Kernel OOM-kills some scope inside the slice on an aggregate breach; the resource-pressure sampler logs new kills with victim scopes, slice `memory.current`, and whether the slice ceiling (vs a scope's own) engaged. Same availability gate and single SECURITY warning as the scope row |
decision: harness-engineering/11 (mechanism): Carries out capping what helper processes hold, per tree and in aggregate, enforced by the kernel rather than the agent.

### instance: Kiro Crew decided macOS gets no agent-tree memory ceiling: no cgroup or Job-object equivalent exists, so the only lever is recycling idle sessions that grew large, never one mid-turn (unmeasured)
file: `docs/decisions/2026-10-09-macos-has-no-agent-tree-memory-ceiling.md`
> - Linux bounds the tree with a cgroup v2 scope (`memory.max`, 65% of host RAM by default) and Windows with a Job object (`JobMemoryLimit`, same default). macOS has no equivalent of either: no cgroup, no Job object, and no per-subtree memory budget in any public interface.
> - The candidates that do exist are not ceilings. macOS accepts `RLIMIT_AS` without enforcing it, and it caps virtual memory, which Node/V8 (kiro-cli and every npm MCP server) overshoots by design. Jetsam is per-process, not per-subtree, and its control interface is private and entitlement-gated. A userspace sampler that kills over a threshold is a reaper racing the growth, not a ceiling.
file: `docs/decisions/2026-10-09-macos-has-no-agent-tree-memory-ceiling.md`
> - Set `session.watchdog_rss_max_mb` to recycle idle sessions that grew large. It never stops a session mid-turn, so it is not a ceiling.
decision: harness-engineering/11 (condition): Where the platform offers no per-tree cap, the Default's cap clause cannot hold; only idle-time release remains, and the decision says so rather than faking a ceiling.

### technique: Kiro Crew kills orphaned MCP server processes in a sweep about every 5 minutes and expires idle sessions after a configured timeout (60 s minimum), shutting their provider down
file: `docs/architecture/resource-protection.md`
> | `_cleanup_orphaned_mcp_servers` | `session_pid.py` | MCP child PIDs | Every ~5 min (periodic sweep) | Yes, runs in `_cleanup_loop` | Scans for orphaned MCP processes, sends SIGKILL |
> | Idle session expiry | `session_parts/sweeps.py` | All sessions | `session.timeout_secs`, clamped up to a 60s minimum; `0` disables the sweep but keeps process hygiene | Yes, runs in `_cleanup_loop` (~5 min interval) | Calls `provider.shutdown()`, removes the session |
decision: harness-engineering/11 (mechanism): Carries out shutting helpers down after inactivity, and reaps helper processes whose owning session is gone.

### technique: KiroCrew's frame-replay corpus marks each fixture live or synthesized: a synthesized one only locks dispatch against refactoring and does not prove the backend emits those shapes. An adapter version bump fails a pin test until re-captured
file: `test/fixtures/acp_frames/README.md`
> All nine backends carry a live capture reaching all seven required classes.
> `codex/` also keeps a synthesized `session.jsonl`. Stated plainly because it
> bounds what the corpus proves: a synthesized fixture locks the dispatch layer's
> behaviour against refactoring, which is what it was built for, and it does
> **not** prove that the backend really emits those shapes. Only a live file
> carries that second proof.
file: `test/fixtures/acp_frames/README.md`
>   captures carry no name. For an adapter pinned in `test/real_adapters/package.json`,
>   `test/test_real_adapter_fixture_pins.py` fails when `agent_version` differs from
>   the pin: a bump means re-capturing, not editing the header. On a red bump PR,
decision: harness-engineering/12 (mechanism): Keeps fakes on real response shapes by recording provenance and forcing a re-capture when the real backend version moves.
