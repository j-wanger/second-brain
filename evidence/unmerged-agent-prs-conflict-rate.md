---
name: About a quarter of unmerged agent pull requests conflicted with their base
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
Simulated merges of open or closed-unmerged coding-agent pull requests conflicted textually at 27.67% overall; Copilot lowest at 15.2%, OpenAI Codex highest at 31.9%, Claude Code 25.9% on only 779 pull requests.

## Sources
- notes/items/arxiv-org-abs-2604-03551.md: AgenticFlict, section 4; merged PRs excluded, so biased toward stale work, with no control for PR age; the agent comparison mixes products and repos; text and table rates disagree

## History
- 2026-11-17 b83: created from AgenticFlict
