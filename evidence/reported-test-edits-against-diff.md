---
name: "Check an agent's reported test edits against the real diff"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Compare the existing test files changed in the actual git diff with the test edits the agent's report lists, so a rule about editing tests is checked by a tool rather than remembered.

## Sources
- notes/items/arxiv-org-abs-2605-18583.md: proposed by the note; would not catch an in-file rewrite of a file legitimately touched

## History
- 2026-11-16 b33: created from Overeager Coding Agents
