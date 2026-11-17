---
name: Label sampled deployed traffic, cluster it, validate the labels
kind: technique
attached_to:
  - {to: measure-oversight-in-deployment, as: technique}
---
A model fills a fixed form per sampled item (autonomy, risk, reversibility, human in the loop); items are clustered, small clusters dropped for privacy, labels are checked on staff-graded samples, and turn duration and approval rates come from telemetry.

## Sources
- notes/items/anthropic-com-research-measuring-agent-autonomy.md: appendix "Validation"; staff graded 200 tool calls and 201 internal sessions

## History
- 2026-11-17 b76: created from Anthropic's Measuring AI agent autonomy in practice
