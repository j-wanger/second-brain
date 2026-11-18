---
name: Publish only allowlisted executable names from shell commands
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
When publishing agent traces, parse each shell command with a real shell parser and keep only executable names that appear on a frozen, reviewed allowlist; arguments are dropped.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: scripts/executable_facts.py with tree-sitter-bash; unmeasured
- sources/repos/uw-syfi__TraceLab.md: scripts/sanitize_round_trace.py: names off the public list become stable custom_N labels; tool inputs are dropped while their character count is kept (unmeasured)

## History
- 2026-11-16 b47: created from the TraceLab repository study
- 2026-11-18 b162: Sources line from a second TraceLab note; statement unchanged
