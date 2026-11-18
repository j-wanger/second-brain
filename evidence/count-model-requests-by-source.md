---
name: Group model requests by their source to find hidden calls
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Group every model request by the harness component that sent it and compare counts and input tokens with each role's expected shape. Hidden side queries show in telemetry grouped by source, not in reading prompts.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the side query was found by grouping OpenTelemetry by query_source, not from prompts
- sources/repos/gist__flamerix.md: grouping api_request events by query_source showed the summary costing more than the main conversation; session logs on disk omit these requests

## History
- 2026-11-17 b78: created from the agent_summary gist
- 2026-11-17 f-b78: moved from record-harness-version to judge-part-changes-by-whole-run (verifier b78, log 11909): grouping requests by sender measures each part's share of calls and cost
- 2026-11-17 b128: Sources line from the repo study of the same gist
