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
- notes/items/github-blog-changelog-2026-10-14-github-actions-workflow-lockfiles-in-public-pre.md: the note's proposal: record each run's resolved environment (action SHAs, image digest, tool versions), so two runs at one commit are proven equal, not assumed

## History
- 2026-11-16 b35: created from the Datadog Test Impact Analysis docs
- 2026-11-16 b35: Sources line added from the Ekstazi paper
- 2026-11-16 b46: also attached to pass-on-one-platform-not-another (created b46), whose failure it guards against
- 2026-11-16 b66: Sources line added from the workflow-lockfiles study
