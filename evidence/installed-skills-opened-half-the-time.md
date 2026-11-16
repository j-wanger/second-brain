---
name: Agents open an installed skill about half the time
aliases: [skill read rate, told versus available]
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence-}
  - {to: score-each-demand, as: evidence+}
---
Agents opened an installed skill in about 48% of tasks unprompted (one model about 20%); told to use it, 94%, with first access moving from step 4.4 to 3.3. Told agents still skipped and contradicted its steps.

## Sources
- notes/items/arxiv-org-abs-2605-23657.md: OpenSkillEval, 100 sampled tasks per agent, non-coding tasks, no interval; step adherence labelled by an agent judge of the same family as some judged agents

## History
- 2026-11-16 b8: created from OpenSkillEval
