---
name: "Advice smells in skill files are common and persist"
aliases: [SKILL.md smells, skill files rarely cleaned up]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations: []
---
Skill files written for agents commonly carry advice smells, and later revisions almost never remove them, so a smell stays unless something checks for it.

## Implementations
- notes/items/arxiv-org-abs-2607-01456.md: the authors treat SKILL.md as a software artifact and build a detector, five static checks plus one LLM prompt, as a basis for linters
- sources/repos/OpenHands__extensions.md: a skill registry's review guide counts wrong setup or data-flow text in a skill as a functional defect, since agents execute it (unmeasured)

## History
- 2026-11-17 f-fix-b63: created (verifier fix-b63, log 10322): no idea covered advice smells in skill files persisting across revisions (f-b59 store_gap), which makes the outcome new for a measured finding; skill-smells-common-and-kept restored and attached
- 2026-11-17 b101: refined with the OpenHands extensions review guide; statement unchanged
