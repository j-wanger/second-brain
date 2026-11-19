---
name: Users approve 93% of permission prompts
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
  - {to: controls-follow-cost-level, as: mixed}
---
In one coding agent, users approved 93% of per-action permission prompts, so the prompt acted as a rubber stamp rather than a check.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: the vendor's figure from its own product; no method given

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
- 2026-11-19 b173: attached to controls-follow-cost-level as evidence+ (owner cost-of-error decision); existing attachments kept
- 2026-11-19 f-b173: on controls-follow-cost-level changed from evidence+ to mixed: supports keeping level A small, limits consent as the level A control (verifier b173, log 23009)
