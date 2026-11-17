---
name: Publish only allowlisted executable names from shell commands
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
When publishing agent traces, parse each shell command with a real shell parser and keep only executable names that appear on a frozen, reviewed allowlist; arguments are dropped.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: scripts/executable_facts.py with tree-sitter-bash; unmeasured

## History
- 2026-11-16 b47: created from the TraceLab repository study
