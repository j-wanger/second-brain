---
name: Rank flaky tests by impact and fix the few at the head
aliases: [flake long tail, manage flakiness, flake impact ranking]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: a labelled retry keeps a flaky failure from blocking work; differs: this one decides which flaky tests get fixed, that one when a retry is allowed"}
  - {to: fix-the-class-at-a-shared-point, type: supports, why: "a ranked list replaces case-by-case flake fixes with one recurring pass over the worst offenders"}
---
Flaky failures concentrate in a few tests. Rank tests by how often they flip and how much work they block, and fix the top ones instead of every flaky test; labelled retries alone may not contain the rest.

## Implementations
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub set out to manage the inevitability of flaky tests rather than fix all, scored each by failures, branches, developers and deploys affected, and fixed the tail of heavy failers
- bound: notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: keeping a build green when a retry passes, with no ledger of flips, can hide a real race that passes 4 runs in 5 (unmeasured)

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post; no idea covered which flaky tests to fix; flaky-head-long-tail, small-ci-flake-long-tail and flake-impact-score-auto-issue attached; bounded by the hidden-race point from the post's comments
- 2026-11-16 b39: flaky-cost-lands-on-attention and more-reruns-weekly-review-few-reruns-needed (evidence+) attached from the flaky-test cost case study; statement unchanged
- 2026-11-16 f-b41: restarted-prs-merged-slower (evidence+) attached, moved from retry-only-on-the-cause (verifier b41, logs 5596, 5597); statement unchanged
- 2026-11-16 f-b46: statement no longer asserts labelled retries contain the rest (unsigned, minimal rewording), since label-only-flake-list-red-normal is attached as evidence- (verifier b46, log 6734)
