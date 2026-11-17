---
name: Read-set test selection ran a small share of tests, miss rate unreported
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence-}
---
Selecting tests by the files each opened when recorded ran a mean of about 5% of tests (median 0.5%) at under 10% of full-run compute. No miss rate or full-run audit is reported.

## Sources
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: Stripe, a 50M-line Ruby monorepo; Linux only

## History
- 2026-11-16 b40: created from Stripe's selective test execution post
- 2026-11-16 f-b40: changed from evidence+ to evidence- on cost-beside-accuracy (verifier b40, log 5762): a cost figure with no miss rate is the case the idea warns against
