---
url: https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/
title: "Analyzing coding agent transcripts to upper bound productivity gains from AI agents"
publisher: "METR"
published: "2026-02-17"
fetched: 2026-11-24
source_type: eval-report
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Analyzing coding agent transcripts to upper bound productivity gains from AI agents (METR, 2026-02-17).

## Items

### 1. technique: METR estimated time savings from 5305 real Claude Code transcripts of 7 staff: an LLM judge estimates no-AI task time, active time sums 10-minute windows with user messages; ~1.5x to ~13x savings, called a soft upper bound.
url: https://metr.org/notes/2026-02-17-exploratory-transcript-analysis-for-estimating-time-savings-from-coding-agents/
> I prototyped this using 5305 Claude Code transcripts generated in January 2026 by 7 METR technical staff
> I used an LLM judge to estimate how long each task would have taken an experienced software engineer without AI tools
> I estimate this by summing 10-minute windows that contain at least one user-typed message in the transcript.
> This method estimates a time savings factor of ~1.5x to ~13x on Claude Code-assisted tasks
> the time savings factor is a soft upper bound for the true uplift that the individuals experienced
> However, this validation is limited – 34 samples are small.
limits: 7 people, one month; judge validated on only 34 labels and likely overestimates no-AI time and success; excludes tasks done without AI; author says the true multiplier is substantially lower.
decision: evaluation/10 (mechanism): An in-use measurement from telemetry and a checked model judge when randomization is not feasible; bounds rather than replaces the Default's RCT.
