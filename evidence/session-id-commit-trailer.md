---
name: Stamp the agent session ID into each commit
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
A commit hook stamps the current agent session ID as a commit trailer, so blame on a line leads to its commits and then to the session transcript that produced it, without committing the transcript.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's commit trailer and its "why file:range" command (read in code; unmeasured)

## History
- 2026-11-16 b46: created from agentsview
