---
name: Grade a test suite by which intended behaviours it checks
aliases: [behavioural coverage, intent-based test adequacy]
kind: principle
parent: measure-checker-on-a-panel
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: score-each-demand, type: overlaps, why: "shared: list each stated demand and check it on its own; differs: here the thing scored is a test suite against documented behaviours, not a task's output"}
---
Applied to judging a test suite: list the behaviours its intent documents and check that some test validates each one. Line coverage and mutation score grade against the code, so a suite can max both and leave behaviours untested.

## Implementations
- notes/items/arxiv-org-abs-2606-10417.md: bFinder extracts expected behaviours from each method's Javadoc and code and maps each test to the behaviours it validates; untested behaviours are the set difference

## History
- 2026-11-16 b56: created from Beyond Coverage and Kill Scores; a child of measure-checker-on-a-panel, since it adds a measure against intent rather than against candidates
