---
name: Protect recovery records from the component that may crash
aliases: [re-run in a fresh process]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: provision-sandbox-on-demand, type: overlaps, why: "shared: a crash where work runs must not destroy the run's record; differs: that one keeps the session's recovery records outside the execution environment that may crash"}
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: both govern retrying a failure; differs: that one bases a retry on the evidence after rechecking the target, this one protects the recovery record from the component that may crash"}
---
Protect the records a run needs to recover, including its final report, from the component that may crash; use a fresh or isolated process for a retry when that protection needs it, not for every retry.

## Implementations
- notes/items/gh-python-cpython-pull-108896.md: CPython moved test re-runs into fresh subprocesses after re-running in the main process lost the final report whenever a test crashed or hung (design rationale, unmeasured)

## History
- 2026-11-16 f-b47: created (verifier b47, log 6929): the b47 store_gap said no idea states that a retry must be isolated so its own crash cannot destroy the run's record, which makes it new, not an attach to retry-only-on-the-cause; rerun-failures-in-fresh-subprocess moved here
- 2026-11-17 f-b64: overlaps relation added for provision-sandbox-on-demand (verifier b64, log 9878); statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/4 (sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md); reviewer-accepted wording (review/harness-engineering-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to provision-sandbox-on-demand); relation why (to retry-only-on-the-cause)
