---
name: On-demand skill files changed behaviour and hurt exact-detail tasks
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: separate-retrieval-from-use, as: evidence+}
---
Splitting a skill into a root and on-demand files raised files opened from 1.18 to 3.85 at flat cost per pass; it helped code repair and security tasks but hurt tasks needing exact formats, numeric thresholds or long pipelines.

## Sources
- notes/items/arxiv-org-abs-2606-11543.md: SkillJuror; the overall difference was not significant and the fanout attribution code is unreleased; late-third skill use rose from 8.5% to 15.5%

## History
- 2026-11-16 b17: created from SkillJuror
