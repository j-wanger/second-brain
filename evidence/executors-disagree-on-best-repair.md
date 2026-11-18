---
name: Different models pick different best repairs
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The best repair position chosen by a 14B model agreed with the 7B agent's choice 32% of the time, against 62% for the 7B with itself; each executor ranked first the method that used its own rollouts.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Section 6; small open models in text games
- sources/repos/lyj20071013__repairs-for-whom.md: repo manuscript; 32% agreement for the 14B model, 29% for a third model, 62% between halves of the 7B's own rollouts

## History
- 2026-11-16 b11: created from Repairs for Whom
