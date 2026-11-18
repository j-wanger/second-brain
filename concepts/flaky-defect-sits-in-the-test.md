---
name: A flaky test's defect usually sits in the test, not the code under test
aliases: [test-only flake fixes]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: fix-the-flaky-head, type: supports, why: "knowing where flake defects sit tells the fixer of a ranked head where to look first"}
status: dropped
demoted_to: flaky-defect-sits-in-the-test
---
A flaky test's defect usually sits in the test itself, not in the code under test: commits that fix flakiness mostly change only test code.

## Implementations
- notes/items/arxiv-org-abs-2207-01047.md: in JavaScript projects, flaky-test fix commits changed test code and rarely the code under test (counts in flaky-fixes-mostly-test-only)

## History
- 2026-11-16 f-b41: created from the JavaScript flaky-test study (verifier b41, log 5603): the b41 log's store_gap said no idea covers where flaky-test defects sit, so the outcome is new, not attach to the nearest timing idea; flaky-fixes-mostly-test-only attached
- 2026-11-16 b64: place-dependent-reds-passed-pre-merge (evidence+) attached from the exe.dev merge-queue study note; statement unchanged
- 2026-11-17 b83: assert-on-marked-lines (technique) attached from the Playwright child-process fixture study; statement unchanged
- 2026-11-18 c: demoted to finding flaky-defect-sits-in-the-test on fix-the-flaky-head: A measured result ('commits that fix flakiness mostly change only test code'), not a rule; it tells the fixer of fix-the-flaky-head's 'top ones' where to look.
