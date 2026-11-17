---
name: AI reviewers were not quieter on their own product's pull requests
status: dropped
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence-}
---
Of 248,640 agent pull requests with AI review, 208,144 had same-product review and 45,269 cross-product. Same-product bots commented more, not less: Copilot 2.35 against 1.49 per PR, Amazon Q 8.08 against 4.94; Codex 0.89 against 0.91.

## Sources
- sources/repos/Niruthiha__AI-AI-CodeReviews.md: GHArchive 2024 to 2026; observational, unmatched PRs, small effect sizes; comment volume, not whether wrong work passed

## History
- 2026-11-17 b100: created from the AI-AI code review replication package
- 2026-11-17 f-b100: dropped (verifier b100, logs 14451 and 14452): a same-product bot is not the maker and comment volume does not measure leniency, so it bears on no stored idea
