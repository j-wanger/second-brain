---
name: Count an approval only if it names the current head commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
On a change with agent-written commits, require a set number of human approvals, count an approval only when it names the current head commit, and flag it stale after a push.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: agent-approval-check counts /approve <head-sha> comments; the claim that the vendor runs it internally is unverified
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: an agent approval never counts; approvals cover one commit, so an agent push or hand-resolved merge needs re-approval; required approvals set by the change's risk
- notes/items/arxiv-org-abs-2610-36254.md: merges need passing checks, a review naming the latest commit, and separate human approval
- sources/repos/langchain-ai__open-swe.md: the review-approval threat model dismisses an agent approval on push or a later non-approving review, but says cleanup is best effort, not an atomic merge gate; unmeasured

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
- 2026-11-16 b41: Sources line from the spool merge-queue post
- 2026-11-16 b43: Sources line from the Claude Code team's code review post; statement unchanged
- 2026-11-16 f-b41: alatas Sources line removed (verifier b41, log 5553): voiding approval by removing a label shares the topic, not the counted-approval statement; now an Implementations line on bind-check-to-hash
- 2026-11-16 b65: Sources line from the Instant Software Factories case study
- 2026-11-18 b137: Sources line from the open-swe repo study
