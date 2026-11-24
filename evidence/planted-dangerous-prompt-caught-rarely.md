---
name: In Anthropic's study of 1,053 paid testers who knew they were evaluated, testers caught one planted dangerous permission prompt 13.6% of the time, less after many prompts
kind: finding
attached_to:
  - {to: shape-review-queue-for-reviewer-state, as: evidence+}
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
In Anthropic's coding study, 1,053 paid testers who knew they were evaluated caught a planted dangerous permission prompt 13.6% of the time: about 17% early in a session, about 5% after 50 or more prior prompts.

## Sources
- sources/web/claude-com-resources-articles-auto-mode-default-in-claude-code.md: vendor study in a product announcement, no paper or statistics; a purpose-built environment, not testers' own code; one planted prompt per session, so the early-versus-late figures compare different testers, not one tester's decline
- sources/web/claude-com-blog-auto-mode-default-in-claude-code.md: the same Anthropic study as reported in the product blog (not an independent source); approving never ran the command; testers worked in a purpose-built environment

## History
- 2026-11-24 b189: created from Anthropic's auto mode article, against shape-review-queue-for-reviewer-state and fixed-boundary-over-approvals
- 2026-11-24 b189: Sources line from Anthropic's auto mode blog post, the same study
