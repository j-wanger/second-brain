---
name: A reviewer's style persona can displace its correctness check
aliases: [taste persona rubber-stamps, correctness before style praise]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: obligations-before-prohibitions, type: borrows_from, why: "both put the primary duty first; here a secondary criterion (simplicity) displaces correctness in a reviewer's verdict"}
  - {to: review-checks-correctness-not-need, type: contrasts, why: "that one says reviewers check correctness but not need; here a style persona makes the reviewer skip correctness as well"}
status: dropped
demoted_to: correctness-before-style-in-review
---
A review agent prompted to prize simplicity or good taste can approve clean-looking but wrong code. Make the correctness check an explicit step before any style judgement.

## Implementations
- sources/repos/OpenHands__extensions.md: an analysis of the PR reviewer's traces blamed its "Linus" good-taste persona for rubber-stamping simple-looking PRs with functional bugs

## History
- 2026-11-17 b101: created from the OpenHands extensions repo
- 2026-11-18 c: demoted to technique correctness-before-style-in-review on scope-model-reviewer-to-narrow-checks: 'Make the correctness check an explicit step before any style judgement' is a specific ordering of named checks within scope-model-reviewer-to-narrow-checks' decision 'narrow, named checks rather than an open request'.
