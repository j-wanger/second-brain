---
name: Group model requests by their source to find hidden calls
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Group every model request by the harness component that sent it and compare counts and input tokens with each role's expected shape. Hidden side queries show in telemetry grouped by source, not in reading prompts.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the side query was found by grouping OpenTelemetry by query_source, not from prompts

## History
- 2026-11-17 b78: created from the agent_summary gist
