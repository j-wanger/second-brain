---
name: A hook's context injection was a silent no-op that unit tests missed
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A plugin's session-start context injection was a silent no-op for a release because of wrong JSON nesting; a live trace found it, its unit tests did not.

## Sources
- notes/items/gh-anthropics-claude-code-issues-89733.md: seatbelt CHANGELOG v0.2.0

## History
- 2026-11-16 b44: created from Claude Code issue 89733 and the seatbelt plugin; only the live effect showed the step never acted
