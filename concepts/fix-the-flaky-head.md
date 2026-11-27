---
name: Prioritize flaky tests by their consequences
aliases: [flake long tail, manage flakiness, flake impact ranking]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: a labelled retry keeps a flaky failure from blocking work; differs: this one prioritizes flaky tests by their consequences, that one when a retry is allowed"}
  - {to: fix-the-class-at-a-shared-point, type: supports, why: "a consequence-based ranking can group flake fixes at a shared point where that helps, alongside case-by-case fixes"}
---
Prioritize flaky tests by severity, recurrence, exposure, blocked work and investigation cost; an infrequent serious defect can outweigh a frequent nuisance. Distinguish repair from mitigation, quarantine and removal, since a passing rerun does not prove a fix.

## Implementations
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: rank by flaked-version counts with the denominator shown rather than a fixed flip-rate threshold, which moved 21% between folds (the note's proposal)
- bound: notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: keeping a build green when a retry passes, with no ledger of flips, can hide a real race that passes 4 runs in 5 (unmeasured)
- notes/items/martinfowler-com-articles-harness-engineering-html.md: at Stripe (second-hand), a detected flaky test opens a ticket with a button that starts an agent to fix it (unmeasured)
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: rank flake fixes by red builds caused, not by the count of flaky tests (the note's proposal)
- notes/items/uber-com-blog-flaky-tests-overhaul.md: flaky tests are skipped in CI except those marked critical, and the coverage lost while a test is disabled is called a deliberate tradeoff
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: a flaky-test budget by count was requested and closed; a count does not scale with suite size (unmeasured)
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: Google reports that its flake mitigations, failing only after 3 in a row and auto-quarantine, delay real breaks or mask real races (Google's stated experience, unmeasured)
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: Meta opens a ticket to the owner when a test's flakiness score trends up, and drops tests that degrade badly or stay unfixed from change-based selection (unmeasured)
- +3 more like these: notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md; notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md; sources/repos/Arize-ai__phoenix.md
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub set out to manage the inevitability of flaky tests rather than fix all, scored each by failures, branches, developers and deploys affected, and fixed the tail of heavy failers
- notes/items/playwright-dev-docs-api-class-testconfig-test-config-fail-on-flaky-tests.md: fail runs on flaky tests only as a later ratchet, once the recorded flakes are fixed (the note's proposal)
- sources/repos/Arize-ai__phoenix.md: Phoenix's eval gate quarantines examples that miss a large share of runs into a non-gating split, a reviewable diff, since retry-once only absorbs low-probability wobble (unmeasured)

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
- 2026-11-16 f-b48: DeFlake flake-record line moved to flake-record-keeps-messages (verifier b48, log 7173); statement unchanged
- 2026-11-16 f-b51: Apple ranking line removed and flakiness-entropy-and-flip-rate (technique) attached instead (verifier b51, logs 7773, 7774): the technique already holds the ranking from this note, and the ranked-list-not-zero framing was the note's application to a project; the 44% speculation line removed (verifier b51, log 7776): the method is unverified and b15 already records it; statement unchanged
- 2026-11-16 b64: refined with the Zed CI refactor study; statement unchanged
- 2026-11-16 b64: flake-masking-delays-real-breaks (evidence+) attached from Danjou's CI-for-agents post; statement unchanged
- 2026-11-17 f-b64: Zed line removed (verifier b64, log 9970): per-test longer timeouts for slow tests neither rank nor fix flaky tests; statement unchanged
- 2026-11-17 f-b64: Danjou/Google flake-masking moved from a finding to an unmeasured Implementations line (verifier b64, log 9975); statement unchanged
- 2026-11-17 b71: refined with Meta's flakiness post; statement unchanged; two-parameter-flake-model attached
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-18 c: reproduce-flake-before-fixing demoted to technique reproduce-flake-before-fixing, attached here ("Reproduce a flaky failure ... before fixing it" is generic test practice with no agent angle; it is a step in carrying out fix-the-flaky-head's "fix the top ones", and its five attached evidence items keep it from a drop.)
- 2026-11-18 c: flaky-defect-sits-in-the-test demoted to finding flaky-defect-sits-in-the-test, attached here (A measured result ('commits that fix flakiness mostly change only test code'), not a rule; it tells the fixer of fix-the-flaky-head's 'top ones' where to look.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/10 (sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md); reviewer-accepted wording (review/verification-10-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/10 (review/verification-10-metadata-2026-11-26.json): relation why (to retry-only-on-the-cause); relation why (to fix-the-class-at-a-shared-point)
