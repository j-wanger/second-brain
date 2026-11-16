---
name: Delete each named guard and require a named test subset to catch it
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Hand-write edits that each delete one named guard (dedupe, capacity, replay, transaction) and require a named subset of tests to catch each; the baseline must pass, and a syntax error counts as invalid, not caught.

## Sources
- notes/items/gh-kkkkhazix-agent-autoloop.md: sim/mutate.ts, 34 edits, a 10-file subset; a code comment says it showed the quick tests catch what the long runs catch (no numbers)

## History
- 2026-11-16 b37: created from agent-autoloop
