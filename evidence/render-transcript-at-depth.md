---
name: Render past transcripts to a chosen depth as model context
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Convert past agent transcripts into compact Markdown that stops at a chosen level of the message hierarchy (session, user, assistant, agent, tool, hook), so a model can review them or distil patterns without the full log.

## Sources
- sources/repos/daaain__claude-code-log.md: cli.py --depth with --format md --compact; user depth keeps only the user's prompts and steering (unmeasured)

## History
- 2026-11-17 b121: created from the claude-code-log repo study
