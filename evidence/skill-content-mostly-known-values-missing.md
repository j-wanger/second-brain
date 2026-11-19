---
name: A frontier model already knew most of a skill; exact values were what it lacked
kind: finding
attached_to:
  - {to: write-skills-as-directives, as: evidence+}
---
Graded leniently, a frontier model already knew 0.700 of a 33-skill corpus's claims without the skills; graded strictly, 0.382 was still missing. Qualifiers and exact values were what the skills supplied.

## Sources
- sources/repos/intel__dokimi.md: docs/skill-novelty-evidence.md; prototype run, not a regression baseline; LLM judge agreeing 0.664 six-way; no human gold yet

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-19 b169: moved from keep-loaded-context-small to write-skills-as-directives (consolidation): model without skills already knew most claims: supports cutting what it knows
