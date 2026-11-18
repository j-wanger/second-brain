---
name: Ask the user after three identical tool calls
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When the last 3 tool calls are the same tool with identical input, the harness raises a permission request to the user instead of letting the run continue silently.

## Sources
- sources/repos/aisa-group__compaction.md: OpenCode doom-loop guard, compared by tool name and serialized input (unmeasured)

## History
- 2026-11-17 b111: created from the aisa-group compaction fork repo study
