---
name: Keep a rule only one skill needs out of automatic injection
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Give each instruction rule an injection scope: a rule only one skill needs is kept out of automatic injection and read explicitly by that skill, since an unconditional rule costs context in every session; a live-loader test checks suppression.

## Sources
- sources/repos/nirecom__agents.md: docs/architecture/claude-code/rules-injection.md, hooks/lib/rules-injection-policy.js

## History
- 2026-11-18 b144: created from the nirecom/agents repo
