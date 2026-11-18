---
name: Skill gains shrink as skill access gets realistic
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
---
On 84 tasks, one agent passed 55.4 with skills forced in, 51.2 when it chose whether to load curated skills, 43.5 with distractors added, 38.4 with retrieved skills only, and 35.4 with none.

## Sources
- notes/items/arxiv-org-abs-2604-04323.md: section 3.3, Claude Code; 3 runs per task, no significance tests reported
- conflicts with: no-skills-beat-skills-untrained

## History
- 2026-11-16 b30: created from the skills-in-the-wild benchmark
- 2026-11-16 b30: conflicts-with line added (Skill or Skip ranks no skills first)
