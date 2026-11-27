---
name: Grade a test suite by which intended behaviours it checks
aliases: [behavioural coverage, intent-based test adequacy]
kind: principle
parent: measure-checker-on-a-panel
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: score-each-demand, type: overlaps, why: "shared: list each stated demand and check it on its own; differs: here the thing scored is a test suite against documented behaviours, not a task's output"}
  - {to: task-instruction-matches-hidden-tests, type: overlaps, why: "shared: identify which stated behaviours are checked and which remain unverified; differs: there the task instruction is also checked for behaviours the tests check but never state"}
---
Applied to judging a test suite: ask which intended behaviours some test actually checks and which remain unverified. Line coverage and mutation score grade against the code, so a suite can score well on both and leave behaviours untested.

## Implementations
- notes/items/arxiv-org-abs-2606-10417.md: bFinder extracts expected behaviours from each method's Javadoc and code and maps each test to the behaviours it validates; untested behaviours are the set difference
- notes/items/arxiv-org-abs-2408-01894.md: AutoE2E scores generated end-to-end tests by feature coverage, the share of ground-truth user features, each an ordered chain ending in a visible outcome, that some test exercises
- bound: notes/items/arxiv-org-abs-2408-01894.md: exercising every feature or clause is not fault detection, since a test can cover each step and assert nothing; keep mutant kill as the main score (unmeasured)

## History
- 2026-11-16 b56: created from Beyond Coverage and Kill Scores; a child of measure-checker-on-a-panel, since it adds a measure against intent rather than against candidates
- 2026-11-16 b70: refined with AutoE2E; statement unchanged
- 2026-11-16 b70: bound line added from AutoE2E
- 2026-11-17 b79: token-mutant-tests-missed-intent-faults (evidence+) attached from the intent-based mutation testing paper; statement unchanged
- 2026-11-18 b148: Implementations line from the AutoE2E repo study; statement unchanged
- 2026-11-18 f-b148: verifier b148 (log 19846): how the crawler orders its exploration does not grade a test suite by intended behaviours; parsaalian__autoe2e line removed; statement unchanged
- 2026-11-19 f-b170: verifier b170 (log 22924): overlaps relation with task-instruction-matches-hidden-tests added; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/9 (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md); reviewer-accepted wording (review/verification-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to task-instruction-matches-hidden-tests)
