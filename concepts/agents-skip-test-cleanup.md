---
name: Agents add tests but rarely clean them up
aliases: [agent test cleanup gap, tests added not pruned]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: agents-add-more-test-doubles, type: overlaps, why: "shared: agent changes add tests more often than other changes; differs: there the doubles inside new tests, here modifying and deleting existing tests"}
---
Coding agents add tests more often than people but modify or delete existing ones less, most of all in cleanup-only changes. Report which existing tests exercise a change and whether the change updated them.

## Implementations
- notes/items/arxiv-org-abs-2610-35297.md: within-repository comparison of agent-supported and human Java PRs; it measures whether a PR adds, modifies or deletes tests, not suite growth; the reporting advice is the paper's section 6.4

## History
- 2026-11-17 f-fix-b79: created (verifier fix-b79, log 12558): the f-b75 store_gap said no idea states how agents maintain test suites, so the outcome is new; agent-prs-add-tests-skip-cleanup restored as its evidence
