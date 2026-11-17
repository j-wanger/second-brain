---
name: A regex gate rule fires on commit messages and heredocs
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Regex gate rules see text, not shell syntax: one gate author's own deny rule fired on commit messages and heredocs, so a raw count of refusals counts false positives as catches.

## Sources
- notes/items/gh-kornysietsma-tool-gate-hook.md: the author's own review findings; no rate given

## History
- 2026-11-16 b46: created from tool-gate-hook
