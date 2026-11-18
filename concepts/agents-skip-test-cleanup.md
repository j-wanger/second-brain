---
name: Agents add tests more often but modify and delete them less
aliases: [agent test cleanup gap, tests added not pruned]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: agent changes add tests more often than other changes; differs: there the doubles inside new tests, here modifying and deleting existing tests"}
status: dropped
demoted_to: agents-skip-test-cleanup
---
Within repositories, coding agents add tests more often than people but modify or delete existing ones less, most in cleanup-only changes, though repositories vary more than this gap. Report which existing tests exercise a change and whether it updated them.

## Implementations
- notes/items/arxiv-org-abs-2610-35297.md: within-repository comparison of agent-supported and human Java PRs; it measures whether a PR adds, modifies or deletes tests, not suite growth; the reporting advice is the paper's section 6.4
- sources/repos/perplexityai__SPACE.md: SPACE's test-economy rules say zero new tests is right when no coverage gap exists, and a review round revises the existing regression test instead of adding one per round (unmeasured)

## History
- 2026-11-17 f-fix-b79: created (verifier fix-b79, log 12558): the f-b75 store_gap said no idea states how agents maintain test suites, so the outcome is new; agent-prs-add-tests-skip-cleanup restored as its evidence
- 2026-11-17 f-fix-b83: name and statement corrected (verifier fix-b83, log 13044): the odds ratios give no absolute rate, so 'rarely' is gone; the statement now says the comparison is within repositories and that the between-repository spread exceeds the average effect
- 2026-11-17 f-fix-b87: verifier fix-b87 (log 13493): restored the supported clause that the gap is largest in cleanup-only changes, which the f-fix-b83 refine dropped unasked; wording tightened to stay within 40 words
- 2026-11-17 f-fix-b91: 'tests a change exercises' restored to 'tests exercise a change' (verifier fix-b91, log 13940): the flip saved no words, was not asked and inverted who exercises whom
- 2026-11-18 b148: Implementations line from the SPACE repo study; statement unchanged
- 2026-11-18 c: demoted to finding agents-skip-test-cleanup on passing-code-still-erodes: 'add tests more often... but modify or delete existing ones less' is a measured pattern; the decision it informs (track what a pass rate hides beside it) is decided by 'a pass rate hides it. Track structure... beside the pass rate'.
