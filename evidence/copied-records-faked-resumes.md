---
name: Copied transcript records faked same-millisecond resumes
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Fork and resume copy transcript records verbatim, uuid included; de-duplicating by session id plus uuid took 18 apparent same-millisecond resumes across 2,504 transcripts to 0.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: a fleet operator's comment on issue #92264

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
