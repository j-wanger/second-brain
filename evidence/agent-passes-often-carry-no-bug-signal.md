---
name: Nearly half of repair agents' passing checks carried no bug signal
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Replayed on buggy code, 46.0% of repair agents' comparable passing validations carried no bug signal, and 23.8% of rollouts closed with no bug-discriminating pass, over 110 tasks and 643 rollouts; one model family, Python only.

## Sources
- notes/items/arxiv-org-abs-2607-28871.md: cross-state replay of agent validation events

## History
- 2026-11-16 b62: created, from arXiv 2607.28871
