---
name: A second agent reviews the diff in a fresh context before the pull request
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before a pull request opens, a second agent reviews the diff in a fresh context, apart from the agent that wrote it.

## Sources
- notes/items/claude-dev-blog-solving-code-review-at-anthropic.md: first-party post; no measurement of this step alone
- sources/repos/uber__submitqueue.md: the autoreview skill runs planner, lens reviewers and consolidator as subagents given nothing from the conversation that wrote the change; the parent only relays

## History
- 2026-11-16 b43: created from the Claude Code team's code review post
- 2026-11-18 b161: Sources line from the SubmitQueue repo note
