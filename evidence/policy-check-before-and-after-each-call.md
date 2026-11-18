---
name: Check the policy before each tool call and again after its output
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Wrap each tool call: append the call to the trace and check the policy before running it, then append its output and check again, raising on any violation without a handler at either point.

## Sources
- sources/repos/invariantlabs-ai__invariant.md: analyzer/monitor.py; deployable as a model or MCP proxy

## History
- 2026-11-17 b132: created from the Invariant Guardrails repository
