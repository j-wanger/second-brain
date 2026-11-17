---
name: Keep an unparseable judge label as its own state
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Record an unparseable judge label as an explicit state rather than silently dropping it from the counts.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: the paper silently dropped one unparseable label; the note draws the habit from it
- sources/repos/JonathanGabor__evilgenie_inspect.md: an unparseable judge reply becomes an explicit error class; a timed-out judge is retried once at minimal reasoning

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
- 2026-11-17 b96: Sources line from the evilgenie_inspect repo
