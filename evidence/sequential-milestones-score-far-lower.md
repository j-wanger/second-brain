---
name: Agents scored far lower when tasks built on their own earlier work
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
  - {to: own-unchecked-output-compounds, as: evidence+}
---
Agents scored over 80% on milestones run alone but at best 38% when the same milestones ran in sequence on their own earlier work; the full resolve rate was about 13%.

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone Sec. 5.2, 98 graded milestones over 7 repos; the drop mixes regressions counted against later milestones with work built on wrong earlier code

## History
- 2026-11-16 b26: created from SWE-Milestone
