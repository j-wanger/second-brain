---
name: Hand regexes over CI logs classified about a third of restarted builds, with parser bugs
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
93 hand regexes over cleaned CI logs found a failure reason for 19,730 of 56,522 restarted builds; checked on sample lines, an unanchored pattern recorded a failure as a pass and another read a group that does not exist.

## Sources
- notes/items/arxiv-org-abs-2003-11772.md: the note checked the two parser bugs on sample lines; it recommends reading the structured suite record instead

## History
- 2026-11-16 b41: created from the Travis CI restarted-builds study
