---
name: Many agent instruction files were touched only once
status: dropped
kind: finding
attached_to:
  - {to: govern-agent-config-like-ci, as: evidence+}
---
In agentic pull requests, 34.4% to 47.7% of agent instruction files per format were touched only once; deleted headings were rarer for security (survival 0.866) than for tool-specific agent config (0.720).

## Sources
- sources/repos/mehedisresearch__AGIT-Template.md: rq3_maintenance in the replication repo; 448 files in 283 repos, one PR-dataset window, so one touch may only mean one touch in that window

## History
- 2026-11-18 b140: created from the instruction-file study's replication repo
- 2026-11-18 f-b140: dropped (verifier b140, log 19138): the share counts only touches inside agent-authored PRs, so a file with many human edits and one agent-PR touch counts as touched once; it cannot support 'edited once'
