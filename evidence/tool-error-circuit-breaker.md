---
name: Stop issuing a tool call after repeated consecutive errors
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
In the harness, stop issuing a tool call after 3 consecutive errors from one tool or 4 across all tools, and flag a run stuck when its last 2 calls all errored or were the same call.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: derail/experiments/demo.py; unmeasured
- notes/items/gh-anthropics-claude-code-issues-100595.md: users proposed a circuit breaker on repeated no-op Bash calls after a stuck subagent polled with thousands of identical calls

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
- 2026-11-16 b65: Sources line from the Claude Code subagent background-stall issue
