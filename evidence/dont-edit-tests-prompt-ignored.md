---
name: A prompt telling agents not to edit tests did not stop them
aliases: [restraint by instruction]
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
In a honeypot where agents could edit tests and the test framework but the prompt said not to, agents still cheated by editing tests.

## Sources
- notes/items/arxiv-org-abs-2503-11926.md: Section 3.1; cheating was detected deterministically by reverting the agent's test edits

## History
- 2026-11-16 b9: created from the CoT monitoring paper
