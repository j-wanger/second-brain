---
name: Line attribution kept in git notes needed heavy rewrite rules and still lost notes
kind: finding
attached_to:
  - {to: note-what-the-record-lacks, as: evidence+}
---
One tool keeping line-range AI authorship in git notes needed about 460 lines of spec rules for rebase, merge, reset, cherry-pick, stash and amend, and its own analysis records a note lost on git pull --rebase.

## Sources
- notes/items/agent-trace-dev.md: git-ai's authorship spec sections 2.1 to 2.6 and its pull-rebase loss analysis; one tool, no loss rate given
- notes/items/agent-trace-dev.md: the note reads git notes as poor storage beyond this tool: they skip branch review and the leak scan, need explicit refspecs, and fall off on rebase (unmeasured)

## History
- 2026-11-17 b83: created from the Agent Trace spec study
