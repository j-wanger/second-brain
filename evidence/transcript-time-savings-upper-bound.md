---
name: "Estimate a coding agent's time savings from real usage transcripts with a judged no-AI time"
kind: technique
attached_to:
  - {to: measure-tool-benefit-not-perceived, as: technique}
---
One exploratory estimate of time saved from real transcripts: a model judges each task's no-AI time, with message windows as a proxy for active time. The ratio is an estimate under assumptions that can omit unlogged work.

## Sources
- sources/web/metr-org-notes-2026-02-17-exploratory-transcript-analysis-for-estimating-time-sa.md: METR exploratory note on its own staff's Claude Code transcripts; the judge was validated on a small label set and likely overestimates no-AI time; tasks done without AI are excluded; the author says the true multiplier is substantially lower

## History
- 2026-11-24 b183: created; a technique for measuring, not asking, a tool's benefit from real use; the savings figure it produced is a soft upper bound, so it is not stored as a finding
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
