---
name: To see where agent budget goes, aggregate traces under semantic labels
aliases: [agent flamegraph, semantic frames]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: judge-part-changes-by-whole-run, type: supports, why: "both look at the whole run; this one shows which activity the budget went to, that one judges a change by the run it sits in"}
status: dropped
demoted_to: profile-agent-budget-by-semantic-labels
---
To see where an agent's budget goes, aggregate its traces under short stable labels for task, phase, action and object, weighted by tokens, time or operations, instead of reading timelines of individual spans.

## Implementations
- sources/repos/eunomia-bpf__agentsight.md: source of the semantic-frame flamegraph technique; no separate instance

## History
- 2026-11-17 f-b124: created (verifier b124, log 17257): the resolver's store_gap said judge-part-changes-by-whole-run does not cover profiling where budget goes, so new rather than attach
- 2026-11-18 c: demoted to technique profile-agent-budget-by-semantic-labels on judge-part-changes-by-whole-run: Aggregating traces 'under short stable labels ... weighted by tokens, time or operations' is a specific way to do judge-part-changes-by-whole-run's 'measuring that part's share' of the run.
