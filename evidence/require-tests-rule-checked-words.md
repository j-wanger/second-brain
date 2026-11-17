---
name: A require-tests hook rule checked for test words, not test runs
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A shipped hook rule meant to require tests checked only that test words appeared in the transcript, not that tests ran, and its exclusion pattern was compared literally, so it always fired.

## Sources
- notes/items/gh-anthropics-claude-plugins-official.md: read in code; issue 5368

## History
- 2026-11-16 b44: created from the hookify plugin in Anthropic's official plugin directory; a check on words, not on resulting state, passes claims without evidence
