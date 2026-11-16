---
name: Grade steps by fixed marker strings, not a model reading the log
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Have the agent print fixed marker strings at named steps ("Issue reproduced", "Issue resolved") and grade them by grep, instead of a model reading the whole trajectory.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: one agent's flags were grepped deterministically; the other's came from an LLM judge, so half the study rests on that judge

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
