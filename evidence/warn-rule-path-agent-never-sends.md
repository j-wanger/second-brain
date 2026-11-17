---
name: Warn when a rule reads a field the agent never sends
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When loading gate rules, warn if a rule's field path starts with a key the agent never sends, so a rule copied from another agent does not silently never match.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: tool-gate-hook's config validator (read in code; unmeasured)

## History
- 2026-11-16 b46: created from tool-gate-hook
