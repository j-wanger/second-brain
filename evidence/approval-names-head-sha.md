---
name: Count an approval only if it names the current head commit
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
On a change with agent-written commits, require a set number of human approvals, count an approval only when it names the current head commit, and flag it stale after a push.

## Sources
- notes/items/gh-anthropics-claude-code-action.md: agent-approval-check counts /approve <head-sha> comments; the claim that the vendor runs it internally is unverified
- notes/items/alatas-dev-blog-ai-agents-made-my-personal-github-repo-need-a-merge-queue-html.md: every push to a queued PR removes the queue label and turns auto-merge off, so the new head needs approval again

## History
- 2026-11-16 b20: created from the Claude Code GitHub Action
- 2026-11-16 b41: Sources line from the spool merge-queue post
