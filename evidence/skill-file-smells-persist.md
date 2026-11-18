---
name: "Advice smells in skill files are common and persist"
kind: finding
attached_to:
  - {to: learned-context-states-facts-not-advice, as: evidence+}
---
Skill files written for agents commonly carry advice smells, and later revisions almost never remove them, so a smell stays unless something checks for it.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: the authors treat SKILL.md as a software artifact and build a detector, five static checks plus one LLM prompt, as a basis for linters
- sources/repos/OpenHands__extensions.md: a skill registry's review guide counts wrong setup or data-flow text in a skill as a functional defect, since agents execute it (unmeasured)

## History
- 2026-11-18 c: demoted from idea skill-file-smells-persist: An observed result (smells are "common" and "later revisions almost never remove them") supporting learned-context-states-facts-not-advice, which bars "advice on how a model should behave" from agent-read files.
