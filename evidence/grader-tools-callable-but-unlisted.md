---
name: Keep grader-only tools callable but out of the agent's tool listing
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Tag tools the grading harness needs, such as state export and import, so the tool proxy still serves calls to them but strips them from the tool list the agent sees, so the agent cannot discover them.

## Sources
- sources/repos/surge-ai__handbook.md: docker/packages/mcp_proxy/mcp_proxy/commands/mcp.py, HIDDEN_FROM_LISTING_TAG (unmeasured; hidden, not access-controlled)

## History
- 2026-11-18 b158: created from the HANDBOOK.md repo study
