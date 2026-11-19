---
name: Run the full suite on sampled runs and record what selection would have run
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: validate-test-selection-against-full-suite, as: technique}
---
On sampled CI runs, execute the full suite while storing what the test selector would have run. Label each miss with the first matching fixed cause, and suggest a rule fix without applying it.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: core/shadow.py; causes budget, new_test, flaky_history, unknown, config_gap, no_link

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-16 b38: Sources line from tach
- 2026-11-16 b40: Sources line from Stripe's selective test execution post
- 2026-11-16 f-b38: tach Sources line removed (verifier b38, log 5271): tach prints a skip count and runs no full suite while recording selections; now a counted Implementations line on measure-checker-on-a-panel
- 2026-11-16 f-b40: Sources line from stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m removed (verifier b40, log 5767): Stripe names no audit; the shadow comparison is the note's plan, held as an applies line
- 2026-11-16 f-m-b39: line from gh-tach-org-tach removed again (verifier m-b39, missed item): a verifier removal (f-b38, log 5271) reverted by the code merge; tach lives as a counted entry on measure-checker-on-a-panel
- 2026-11-19 b170: also attached to validate-test-selection-against-full-suite as technique (consolidation): member of the new idea validate-test-selection-against-full-suite: the full suite run beside the selector labels its misses; it stays on measure-checker-on-a-panel
