---
name: "A reviewer's style persona can displace its correctness check"
kind: technique
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: technique}
---
A review agent prompted to prize simplicity or good taste can approve clean-looking but wrong code. Make the correctness check an explicit step before any style judgement.

## Sources
- sources/repos/OpenHands__extensions.md: an analysis of the PR reviewer's traces blamed its "Linus" good-taste persona for rubber-stamping simple-looking PRs with functional bugs

## History
- 2026-11-18 c: demoted from idea correctness-before-style-in-review: 'Make the correctness check an explicit step before any style judgement' is a specific ordering of named checks within scope-model-reviewer-to-narrow-checks' decision 'narrow, named checks rather than an open request'.
