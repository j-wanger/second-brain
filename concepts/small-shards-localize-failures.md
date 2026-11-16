---
name: Small shards make a failure point to its cause
aliases: [shard by owner]
kind: tradeoff
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: fork-state-per-stage, type: overlaps, why: "shared: isolate parts so one failure does not blur another; differs: that one splits stages of a run, this splits one change"}
---
Split a large change into small shards, each tested on its own, so a failure points to the part that caused it. The price is more test runs.

## Implementations
- notes/items/sourcegraph-com-blog-large-scale-code-changes.md: Google's Rosie shards a large change by ownership and runs each shard through its own test pipeline (unmeasured)
- notes/items/gh-gastownhall-gastown.md: a batch merge queue runs gates on the stack tip, retries once for flaky tests, then bisects to isolate the failing request (unmeasured)

## History
- 2026-11-16 b12: created from Sourcegraph's large-scale changes post (Google SWE book ch. 22); no idea covers splitting one change to attribute failures
- 2026-11-16 b14: whole-module-beat-per-function (evidence-) attached from Commit0: smaller units of generation also cost quality, not only test runs; statement unchanged
- 2026-11-16 f-b14: whole-module-beat-per-function detached and moved to the new idea generation-unit-size-matters (verifier b14: the finding is about the unit of generation, not sharding a change for testing); statement unchanged
- 2026-11-16 b31: refined with Gas Town; statement unchanged
