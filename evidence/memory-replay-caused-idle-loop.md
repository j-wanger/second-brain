---
name: Replaying stored memory every turn caused a do-nothing loop
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
A memory block replayed into context on every turn re-injected a stale role event each time, and the agent fell into a do-nothing loop.

## Sources
- notes/items/gh-mksglu-context-mode.md: issue #856, cited in a code comment; one case, not measured

## History
- 2026-11-16 b53: created from context-mode
