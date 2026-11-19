---
name: A similar co-installed skill diverts the agent from the intended one
aliases: [skill conflict]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
  - {to: score-each-demand, as: evidence+}
---
Beside a similar skill, use of the installed skill fell 19.9 points (unrelated skill: 5.9) and exclusive-requirement fidelity 5.6, while task completion held. Even alone, the skill's core requirements were met only 57.3% of the time.

## Sources
- notes/items/arxiv-org-abs-2610-11647.md: 312 pairs, 6,368 Claude Code runs; Codex with gpt-5.x dropped 18.2 points

## History
- 2026-11-16 b5: created from One Skill Too Many
- 2026-11-19 b169: sign on keep-loaded-context-small changed from evidence- to evidence+ (consolidation role flag): one more loaded similar skill cut use of the installed one, so extra loaded content spread errors, which supports the claim
- 2026-11-19 f-b169: verifier b169 (log 22616): sign on keep-loaded-context-small set to mixed: one more loaded similar skill cut use of the intended one (supports) while task completion held (limits 'its errors spread to everything')
