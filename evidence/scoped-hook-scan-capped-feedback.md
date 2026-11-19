---
name: An in-loop hook scans touched files only and caps its feedback
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A scan hook that runs inside the agent loop checks only touched files, with formatters, linters, audits and typecheck off, and caps the feedback it returns at 20 findings.

## Sources
- notes/items/gh-scanaislop-aislop.md: src/hooks/io/scoped-scan.ts
- sources/repos/scanaislop__aislop.md: repo study, the PostToolUse adapter scans only the files just edited and returns a JSON verdict capped at 20 findings; a hook crash returns 0 (fails open)

## History
- 2026-11-16 b38: created from aislop
- 2026-11-18 b154: Sources line from the aislop repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): hook feedback text capped for the agent
