---
name: Showing only the failing table-test case raised fixes
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
Deleting sibling table-test cases before the model saw the test moved fixes from 160 to 194; without it a baseline worked on the wrong case about 60% of the time.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Section IV-C; one run, rerun-judged

## History
- 2026-11-17 b73: created from the FlakyGuard paper
