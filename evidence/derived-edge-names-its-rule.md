---
name: "Each derived link names the versioned rule that made it"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Infer nothing at load; derive links only on request from named, versioned rules. Every derived edge names the rule and version that made it, and a rule lacking the fields it needs produces no edge.

## Sources
- notes/items/gh-yzhao062-agentpile.md: deps.py rules such as tool_call_id_v1 and value_flow_v1

## History
- 2026-11-17 b69: created from agentpile
