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
- notes/items/martinfowler-com-articles-harness-engineering-html.md: at Stripe (second-hand), a detected flaky test opens a ticket with a button that starts an agent to fix it (unmeasured)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: rank flake fixes by red builds caused, not by the count of flaky tests (the note's proposal)
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: keep the run id and both attempts' logs of a same-commit red-then-green in the flake record before logs expire (the note's proposal)
- notes/items/uber-com-blog-flaky-tests-overhaul.md: flaky tests are skipped in CI except those marked critical, and the coverage lost while a test is disabled is called a deliberate tradeoff
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: a flaky-test budget by count was requested and closed; a count does not scale with suite size (unmeasured)
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: fail runs on flaky tests only as a later ratchet, once the recorded flakes are fixed (the note's proposal)
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: Apple scores flakiness per test over time with a confidence, to rank what to fix and spot trend changes; the useful output is a ranked worst-first list for one fix lane, not zero
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: rank by flaked-version counts with the denominator shown rather than a fixed flip-rate threshold, which moved 21% between folds (the note's proposal)
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: the abstract's 44% flakiness cut may come from excluding flaky results, which demotes failures rather than fixing them (the case to avoid, inferred)

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post; no idea covered which flaky tests to fix; flaky-head-long-tail, small-ci-flake-long-tail and flake-impact-score-auto-issue attached; bounded by the hidden-race point from the post's comments
- 2026-11-16 b39: flaky-cost-lands-on-attention and more-reruns-weekly-review-few-reruns-needed (evidence+) attached from the flaky-test cost case study; statement unchanged
- 2026-11-16 f-b41: restarted-prs-merged-slower (evidence+) attached, moved from retry-only-on-the-cause (verifier b41, logs 5596, 5597); statement unchanged
- 2026-11-16 b48: refined with Böckeler's harness-engineering article (Stripe); statement unchanged
- 2026-11-16 b48: refined with the Microsoft flaky-test lifecycle study; statement unchanged
- 2026-11-16 b48: refined with Google's Flakiness Debugger paper; statement unchanged
- 2026-11-16 b48: refined with Uber's flaky-tests overhaul post; statement unchanged
- 2026-11-16 b48: refined with the Playwright failOnFlakyTests note; statement unchanged
- 2026-11-16 b48: refined with the Playwright failOnFlakyTests note (ratchet); statement unchanged
- 2026-11-16 f-b46: statement no longer asserts labelled retries contain the rest (unsigned, minimal rewording), since label-only-flake-list-red-normal is attached as evidence- (verifier b46, log 6734)
- 2026-11-16 b51: refined with Apple's flaky-test ranking paper (three lines); statement unchanged
