---
name: Judge the next action by reporting only violations that involve it
kind: technique
attached_to:
  - {to: authorize-tool-calls-as-a-set, as: technique}
---
Evaluate the policy over past plus pending events, but report only violations whose matched variables include a pending event, so the guard judges the next action in context without re-raising old violations.

## Sources
- sources/repos/invariantlabs-ai__invariant.md: analyzer/policy.py first_pending_idx check

## History
- 2026-11-17 b132: created from the Invariant Guardrails repository
