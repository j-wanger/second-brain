---
name: "To see where agent budget goes, aggregate traces under semantic labels"
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
To see where an agent's budget goes, aggregate its traces under short stable labels for task, phase, action and object, weighted by tokens, time or operations, instead of reading timelines of individual spans.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: source of the semantic-frame flamegraph technique; no separate instance

## History
- 2026-11-18 c: demoted from idea profile-agent-budget-by-semantic-labels: Aggregating traces 'under short stable labels ... weighted by tokens, time or operations' is a specific way to do judge-part-changes-by-whole-run's 'measuring that part's share' of the run.
