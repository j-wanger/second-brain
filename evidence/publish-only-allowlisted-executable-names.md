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
- 2026-11-18 b162: Sources line from a second TraceLab note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21463): sources/repos/uw-syfi__TraceLab.md line removed: notes/items/gh-uw-syfi-tracelab.md already sources the same trace-publishing allowlist; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
