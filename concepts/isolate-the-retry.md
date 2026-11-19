---
name: A retry runs isolated so its crash cannot lose the run's report
aliases: [re-run in a fresh process]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: provision-sandbox-on-demand, type: overlaps, why: "shared: a crash where work runs must not destroy the run's record; differs: that one keeps the session outside a sandbox created on demand"}
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: both govern retrying a failure; differs: that one decides whether to retry by the cause, this one how the retry runs so it cannot destroy the record"}
---
Run a retry of a failure in a fresh, isolated process, so a crash or hang during the retry cannot destroy the run's final report.

## Implementations
- notes/items/gh-python-cpython-pull-108896.md: CPython moved test re-runs into fresh subprocesses after re-running in the main process lost the final report whenever a test crashed or hung (design rationale, unmeasured)

## History
- 2026-11-16 f-b47: created (verifier b47, log 6929): the b47 store_gap said no idea states that a retry must be isolated so its own crash cannot destroy the run's record, which makes it new, not an attach to retry-only-on-the-cause; rerun-failures-in-fresh-subprocess moved here
- 2026-11-17 f-b64: overlaps relation added for provision-sandbox-on-demand (verifier b64, log 9878); statement unchanged
