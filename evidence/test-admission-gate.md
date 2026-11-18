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
- +1 more like these: sources/repos/MSR-Orchard__execcritic.md (the test agent's prompt says a clean base failure is necessary but not sufficient; it must argue the assertion is the behaviour the issue requires; unmeasured)
- sources/repos/astral-sh__uv.md: the fix agent must confirm the regression test fails for the reported reason before changing production code, and leave the checkout unchanged when the fix is speculative or needs a design decision; unmeasured
- sources/repos/google-gemini__gemini-cli.md: applied to hand-written behavioral evals, whose README asks for tests that failed before the prompt or tool change; no skip rule; unmeasured
- sources/repos/prime-radiant-inc__shepherd-pr.md: a fix for a review finding needs a test shown to fail when the fix is reverted or mutated; a test passing with and without the change is not evidence (skill text, unmeasured)
- sources/repos/webpro-nl__knip.md: AGENTS.md: for a fix, revert the source change and confirm the new test fails for the reported reason; reports or fixes for unreproduced problems are rejected (unmeasured)

## History
- 2026-11-16 b4: created from ExecCritic
- 2026-11-16 b14: Sources line from the ExecCritic repo; statement unchanged
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
- 2026-11-16 b26: Sources line from SWE-Mutation; statement unchanged
- 2026-11-16 f-b54: Sources line from Willison's red/green TDD chapter, replacing red-green-phrase (verifier b54, log 8093)
- 2026-11-17 f-b98: Sources line from the ExecCritic repo study (verifier b98, log 14269), moved from checker-sees-intent-not-code
- 2026-11-17 b115: Sources line from the uv repo study; statement unchanged
- 2026-11-17 b129: Sources line from the Gemini CLI repo study; statement unchanged
- 2026-11-18 b149: Sources line from the shepherd-pr repo study
- 2026-11-18 f-b163: Sources line from the knip repo study (verifier b163: missed fail-before-fix rule)
