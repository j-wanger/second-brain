---
name: Affected tests after each edit, the whole suite before finishing
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Tell the agent to run only the tests its change affects after each edit, and the whole suite once before it finishes, so selection speeds the loop but never decides done.

## Sources
- notes/items/vitest-dev-config-experimental.md: Vitest's two-line AGENTS.md snippet for --since-last-run

## History
- 2026-11-16 b40: created from the Vitest experimental config docs
