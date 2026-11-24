---
repo: perplexityai__SPACE
lens: coverage
---
## Items

### instance: SPACE keeps pre-booted paused-VM sandboxes in a warm pool because a cold Kubernetes create costs seconds on the request path; the cold on-demand create stays the correctness path and every miss falls back to it (unmeasured)
file: `docs/space/design/warm-pools.md`
> ## Why warm pools exist
>
> A cold Kubernetes create pays for pod creation, scheduling, CNI and IP
> propagation, shim startup, node-local VM boot and proxy readiness on the
> request path. That adds up to seconds. A warm pool does that work before
> demand: it keeps pods whose paused VM already runs the template. A create
> becomes a database claim plus a wake.
>
> The pool is an optimization only. The cold, on-demand create path stays the
> correctness path. Any miss, mismatch or unsafe condition falls back to it.
decision: harness-engineering/11 (condition): Creating the sandbox only on demand changes when cold creation costs seconds on the request path: pre-boot a pool, keeping on-demand creation as the fallback.

### technique: SPACE sizes each warm sandbox pool from demand: one ready slot per 10 sandboxes in the last 24 hours, between a per-release floor and ceiling, with a 10-sandbox threshold so one-off templates create no floor
file: `docs/space/design/warm-pools.md`
> 3. Also select up to `retain_releases` older releases with at least 10
>    sandboxes for that exact release and policy shape in the last 24 hours,
>    busiest first.
> 4. Upsert an `autoscaler` config for each selected release, with
>    `target = min(max_ready_slots, max(min_ready_slots, ceil(demand / 10)))`.
file: `docs/space/design/warm-pools.md`
> The demand threshold and the per-policy cap stop a one-off or
> caller-controlled series of content hashes from creating unbounded floors.
> The lookback, the threshold and the ratio of one ready slot per 10 sandboxes
> are fixed in the controller.
decision: harness-engineering/11 (mechanism): Keeping resources warm is bounded by observed demand, the same pay-only-when-likely-used rule as cache warming applied to sandboxes.
