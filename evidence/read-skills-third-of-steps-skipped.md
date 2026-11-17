---
name: Agents that read a skill still skipped about a third of its steps
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: score-each-demand, as: evidence+}
---
On traces where agents fetched a skill, the best compliance with its required steps was 0.638, so about a third of steps were skipped after reading; the best overall skill-use score was 0.613.

## Sources
- notes/items/arxiv-org-abs-2608-04828.md: Skill-Use benchmark, 79 skills, 177 tasks, eight models in two harnesses; many rubric items LLM-judged (ICC 0.53)
- sources/repos/JinyiHan99__Skill-Use-Bench.md: README results; best SU 0.613 and best triggered-only compliance 0.638 across eight models and two harnesses; only a subset of the benchmark is released

## History
- 2026-11-16 b33: created from Skill-Use
- 2026-11-17 f-b96: Sources line from the Skill-Use-Bench repo (verifier b96, log 14084)
