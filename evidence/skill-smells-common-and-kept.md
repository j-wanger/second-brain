---
name: Popular skill files nearly all carried advice smells, and kept them
kind: finding
attached_to:
  - {to: learned-context-states-facts-not-advice, as: evidence+}
---
Of 238 popular SKILL.md files, 237 had at least one smell taken from grey-literature advice (mean 10.5); Rationalization Loophole appeared in 94%. Rerun on every commit of 142 skills, smells were almost never removed.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: RQ2 and RQ4; smells are absence checks against blog consensus, not measured harms

## History
- 2026-11-16 b59: created from the SKILL.md smells paper
- 2026-11-16 f-b59: dropped (verifier b59, log 9042): the 142 skills were multi-commit, so they were revised; only blog-derived absence smells persisted, which says nothing about content change rate, so no support for hand-notes-hold-what-rarely-changes, and no other idea fits
- 2026-11-17 f-fix-b63: restored and attached to the new idea skill-file-smells-persist as evidence+ (verifier fix-b63, log 10322): a measured finding dropped with a 'no idea covers' store_gap makes the outcome new
