---
name: Key a recorded pass by its environment
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
  - {to: pass-on-one-platform-not-another, as: technique}
---
Key any "already passed" record by OS platform and version, architecture and runtime version, so a pass in one environment never stands in for another.

## Sources
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: the client sends these with the commit before asking which suites may be skipped
- notes/items/doi-org-10-1145-2771783-2771784.md: a dependency record from one platform misses branches that run only on another, so keep records per platform or always run platform tests there (the note's rule)

## History
- 2026-11-16 b35: created from the Datadog Test Impact Analysis docs
- 2026-11-16 b35: Sources line added from the Ekstazi paper
- 2026-11-16 b46: also attached to pass-on-one-platform-not-another (created b46), whose failure it guards against
