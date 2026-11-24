---
name: Bound a coding agent's time savings from real usage transcripts with a judged no-AI time
kind: technique
attached_to:
  - {to: measure-tool-benefit-not-perceived, as: technique}
---
Bound a coding agent's time savings from real usage transcripts: an LLM judge estimates each task's time without AI, active time sums 10-minute windows holding a user-typed message, and the ratio is read as a soft upper bound.

## Sources
- sources/web/metr-org-notes-2026-02-17-exploratory-transcript-analysis-for-estimating-time-sa.md: METR exploratory note on its own staff's Claude Code transcripts; the judge was validated on a small label set and likely overestimates no-AI time; tasks done without AI are excluded; the author says the true multiplier is substantially lower

## History
- 2026-11-24 b183: created; a technique for measuring, not asking, a tool's benefit from real use; the savings figure it produced is a soft upper bound, so it is not stored as a finding
