---
repo: openclaw__openclaw
lens: removal
---
## Items

### finding: Dropped returning raw JSON error payloads as the output of failed exec tool calls; models parroted them back to users. Timeouts and other non-success outcomes now return plain text (the case to avoid)
file: `CHANGELOG/2026.3.22.md`
> - Agents/exec: return plain-text failed tool output for timeouts and other non-success exec outcomes so models no longer parrot raw JSON error payloads back to users. (#52508) Thanks @martingarramon.
limits: none stated

### finding: Dropped writing dreaming phase blocks inline into daily memory files (default now separate files); daily memory was dominated by structured candidate output and the ingestion scanner competed with hundreds of phase-block lines per run (the case to avoid)
file: `CHANGELOG/2026.4.15.md`
> - Dreaming/memory-core: change the default `dreaming.storage.mode` from `inline` to `separate` so Dreaming phase blocks (`## Light Sleep`, `## REM Sleep`) land in `memory/dreaming/{phase}/YYYY-MM-DD.md` instead of being injected into `memory/YYYY-MM-DD.md`. Daily memory files no longer get dominated by structured candidate output, and the daily-ingestion scanner that already strips dream marker blocks no longer has to compete with hundreds of phase-block lines on every run.
limits: none stated (inline stays available as an opt-in)
