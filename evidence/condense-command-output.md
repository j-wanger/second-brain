---
name: "Condense each command's output before the agent sees it, with tiered fallback"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Rewrite the agent's shell commands through per-command filters that condense output, such as parsing a test runner's JSON to counts and failure details, falling back to regex and then truncated passthrough when parsing fails.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's filters; read, not run; the note infers trimming may drop the exact line a fix needs, which must be measured

## History
- 2026-11-16 b14: created from rtk
