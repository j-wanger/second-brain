---
id: verification/7
theme: verification
question: How to keep the checker and its checks trustworthy
status: proposed
ideas:
- behaviour-coverage-against-intent
- checks-judged-by-action
- exceptions-retire-by-check
- fix-the-flaky-head
- measure-checker-on-a-panel
- more-findings-dilute-each
- pass-on-one-platform-not-another
- remeasure-checker-on-change
- small-shards-localize-failures
- test-under-users-conditions
- tests-own-their-data
- thresholds-need-provenance
- time-bound-measures-the-platform
- wait-on-the-condition-not-time
---
**Default:** Score the checker on a panel of valid alternatives it must accept and wrong candidates it must reject [[measure-checker-on-a-panel]], and re-measure it against independent labels whenever its model, prompt, transport or inputs change, auditing a sample of live verdicts [[remeasure-checker-on-change]]. Count a finding nobody acts on as a false positive, per check, and reword, demote or retire checks left unacted [[checks-judged-by-action]]. Keep each failure attributable: exception-list entries state when they retire and code checks it [[exceptions-retire-by-check]]; tests create the data they assert on [[tests-own-their-data]]; large changes split into shards tested alone [[small-shards-localize-failures]]; flake work goes to the tests that flip and block most [[fix-the-flaky-head]], never by making tests kinder than users' conditions [[test-under-users-conditions]].
**Why:** A measured error holds only for the setup it was measured on, and stale exceptions or drifting data hide failures.
**Changes when:** Acted-on rates also measure the team: many rejected bot comments were valid [[rejected-review-comments-often-valid]]. Exception: a full mutant kill score hid a suite that checked nothing [[crash-kills-hid-stripped-body]], so grade suites against the behaviours their intent lists [[behaviour-coverage-against-intent]].

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 7; ideas placed by the principles dry run (review/principles/)
