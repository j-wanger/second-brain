---
name: One fresh session per task beat all tasks in one session
kind: finding
attached_to:
  - {to: one-unit-per-fresh-session, as: evidence+}
---
Acquiring 50 database features without witnesses, one fresh session per task completed 74% against 4% for all tasks in one session.

## Sources
- notes/items/arxiv-org-abs-2610-14161.md: Gungnir, OpenCode with deepseek-flash on DuckDB; each condition appears to be one run with one model, no repeats or significance test (the note's inference)

## History
- 2026-11-16 f-b52: created (verifier b52, missed item at log 7834): the session-shape result was folded into exact-match-acceptance-hardcoded and never reached one-unit-per-fresh-session
