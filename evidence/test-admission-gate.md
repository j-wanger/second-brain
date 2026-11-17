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
- notes/items/gh-msr-orchard-execcritic.md: the repo's qualification gate: accepted only on a clean assertion failure on the buggy base; collection errors, a pass on base and empty output are rejected
- notes/items/arxiv-org-abs-2606-26300.md: tasks are accepted only if the verifier fails before the fix and passes after; the authors say this proves the task runs and discriminates, not that tests match the instruction
- notes/items/arxiv-org-abs-2605-22175.md: a test claimed to pin a recorded failure must fail on the fix commit's parent; a platform-specific pin needs that platform
- notes/items/simonwillison-net-guides-agentic-engineering-patterns.md: 'use red/green TDD'; unmeasured

## History
- 2026-11-16 b4: created from ExecCritic
- 2026-11-16 b14: Sources line from the ExecCritic repo; statement unchanged
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
- 2026-11-16 b26: Sources line from SWE-Mutation; statement unchanged
- 2026-11-16 f-b54: Sources line from Willison's red/green TDD chapter, replacing red-green-phrase (verifier b54, log 8093)
