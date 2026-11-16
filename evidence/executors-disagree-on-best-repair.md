---
name: Different models pick different best repairs
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The best repair position chosen by a 14B model agreed with the 7B agent's choice 32% of the time, against 62% for the 7B with itself; each executor ranked first the method that used its own rollouts.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Section 6; small open models in text games

## History
- 2026-11-16 b11: created from Repairs for Whom
