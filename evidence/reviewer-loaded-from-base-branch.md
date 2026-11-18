---
name: Load the reviewer from the base branch, not the pull request
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Check out the base commit and load the review agent's prompt and skills from the target branch, so a pull request cannot rewrite its own reviewer.

## Sources
- notes/items/epho-io-blog-code-review-agent-in-ci.md: CI review workflow; a guard also skips fork pull requests so secrets stay out of outside code
- sources/repos/astral-sh__uv.md: the review job copies its prompt, schema, AGENTS.md and style guides from the base before checking out the PR head, and fails if the review changed the checkout; unmeasured

## History
- 2026-11-17 b72: created from the epho CI review post
- 2026-11-17 b115: Sources line from the uv repo study; statement unchanged
