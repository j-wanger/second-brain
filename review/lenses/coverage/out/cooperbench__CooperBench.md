---
repo: cooperbench__CooperBench
lens: coverage
---
## Items

### finding: In CooperBench core-subset team runs on Docker, concurrency 10 had member agents hit the 120 s docker run startup timeout (20 parallel container creations); at concurrency 3 that timeout was avoided
file: `docs/BENCHMARK_RESULTS.md`
> 5. **`cx_team_core` (Docker, c=10)** — 0/10.  Member agents hit the
>    120 s `docker run` startup timeout because team mode pairs codex's
>    lead with msa's docker env, and 20 parallel container creations
>    were too many.
file: `docs/BENCHMARK_RESULTS.md`
> 7. **`cx_team_core_v3` (Docker, c=3)** — 2/10.  Concurrency low enough
>    to avoid the docker-run timeout; failures were all merge-conflict
>    union-strategy artifacts.
file: `docs/BENCHMARK_RESULTS.md`
> 9. **`cc_team_core` (Docker, c=10)** — 2/10.  Same docker-startup
>    issue as codex (2 tasks died at container creation), but milder
>    because cc only spawns one container per agent.
limits: 10-pair core subset, one run per configuration; the c=3 runs also changed other things, so it is not a clean concurrency ablation. Store has core-numbers-took-five-reruns from the same doc, but on rerun count, not the concurrency limit.
decision: harness-engineering/8 (supports): Agents in flight exceeded a shared host constraint (container startup), and lowering the cap removed that failure.
