---
name: Append a recency-weighted success rate to each tool's description
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Compute each tool's success rate over its last 50 runs, weighting each run by 0.8 per day of age, and append it to the description as a performance score; tools whose failure rate exceeds 0.5 can be filtered out.

## Sources
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: task_search.py and tool_descriptions.py; unmeasured

## History
- 2026-11-17 b103: created from the tool-description replication package
