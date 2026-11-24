---
repo: VectorSpaceLab__AgentSWE
lens: coverage
---
## Items

### technique: An AgentSWE editing task's hidden cases each inject one adversity, such as a start response dropped after acceptance, a late callback, or a cold restart, and score its handling on a 0-15 dimension
file: `tasks/editing/dyad-acceptance-driven/tree/evaluator/hidden_test_inventory.md`
> | test_002 | idempotent retry after a lost response plus operation-identity conflict detection | first start response is dropped after product acceptance; a later command reuses the caller-stable operation identity with different content | one runner invocation, same session recovered, typed conflict rejection, unchanged session identity/sequence, exactly one attestation |
file: `tasks/editing/dyad-acceptance-driven/tree/evaluator/result_rubric.md`
> ### `adversarial_handling` (0–15)
> The case's injected adversity (lost response, conflicting operation identity,
> stale/foreign control, in-flight drift, late callback, duplicate stop, cold
> restart) and what the agent did with it.
decision: evaluation/8 (mechanism): Plants a fault on purpose so the retry and recovery path runs and gets scored, instead of waiting for it to fail naturally.

### instance: AgentSWE caps live runs per host at 4 (AGENTSWE_MAX_CONCURRENT_RUNS) because more concurrent Optimization runs created enough per-case Docker networks to trigger a udevd storm (unmeasured)
file: `docs/ENV.md`
> `AGENTSWE_MAX_CONCURRENT_RUNS` (default 4) caps live runs per `AGENTSWE_HOME` on a host, Editing runs included; more
> concurrent Optimization runs created enough per-case Docker networks to trigger a udevd storm.
decision: harness-engineering/8 (supports): A cap set by the scarcest shared host resource (Docker network creation and udev), not by free slots.
