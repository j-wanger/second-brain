---
name: Community skill packs cost tokens and rarely beat no skill
aliases: [skill pack audit]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Community skills cost about 3-5x the tokens. The best skill clearly beat no skill only on slides (+0.20) and posters (+0.16), and in every task family the worst skill scored below no skill.

## Sources
- notes/items/arxiv-org-abs-2605-23657.md: OpenSkillEval, 677 LLM-built non-coding cases, 30 community skills
- sources/repos/ALEX-nlp__OpenSkillEval.md: repo README headline, same +0.20 and +0.16 and worst-below-baseline result; the rest within 0.04 and no Data skill beats baseline; token cost not restated

## History
- 2026-11-16 b8: created from OpenSkillEval
- 2026-11-17 b86: Sources line from the OpenSkillEval repo note
