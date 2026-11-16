---
name: Admit a generated test only if it fails on the unfixed code
aliases: [fail-on-base gate]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before a generated test may judge a fix, run it on the original code; it must fail cleanly there. With no qualifying test, skip the feedback loop. This proves the test sees a failure, not that it matches the issue.

## Sources
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic admission gate, up to 5 resubmissions; trained tester's base-to-gold rate rose from 22.2% to 62.2%

## History
- 2026-11-16 b4: created from ExecCritic
