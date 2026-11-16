---
name: Make every harness feature a named switch with an explain command
aliases: [bare loop plus switches, harness explain diff]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Build the harness as a bare loop where each extra feature is a named switch. An explain command prints the exact first request and diffs two switch sets, and a hash covers code, prompts and switches.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: an 800-line harness with 11 switches; a feature that cannot be turned off cannot be measured (unmeasured)

## History
- 2026-11-16 b9: created from g-harness-evals
