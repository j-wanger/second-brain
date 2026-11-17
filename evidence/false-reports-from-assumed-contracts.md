---
name: "False bug reports came mostly from contracts the authors never meant"
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
The main cause of false bug reports from an agent testing libraries was intent ambiguity: it assumed a contract the authors never meant, such as a dict subclass behaving like a dict.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: Section 5; qualitative, from 50 sampled reports

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
