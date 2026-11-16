---
name: "Check an agent's claims against the tool results it received"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Check a run against its own observations: confirm every declared required tool call happened, recompute stated totals from the tool results received, and fullmatch each tool result against its declared shape.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: required_coverage, total_consistency, tool_contract

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
