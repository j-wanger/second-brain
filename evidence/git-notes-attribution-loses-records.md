---
name: Line attribution kept in git notes needed heavy rewrite rules and still lost notes
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence-}
---
One tool keeping line-range AI authorship in git notes needed about 460 lines of spec rules for rebase, merge, reset, cherry-pick, stash and amend, and its own analysis records a note lost on git pull --rebase.

## Sources
- notes/items/agent-trace-dev.md: git-ai's authorship spec sections 2.1 to 2.6 and its pull-rebase loss analysis; one tool, no loss rate given

## History
- 2026-11-17 b83: created from the Agent Trace spec study
- 2026-11-17 f-b83: moved from note-what-the-record-lacks (evidence+) to derived-knowledge-checkable-against-origin as evidence- beside reattach-orphaned-records-by-patch-id (verifier b83, log 12702): records keyed to commits needed heavy upkeep and still dropped on history rewrite, a limit on keeping the link to the origin; AI authorship is what git history cannot show, so it does not support noting only what the record lacks
- 2026-11-17 f-b83: second Agent Trace Sources line removed (verifier b83, log 12706): the general unmeasured case against git notes as storage does not support this statement; no idea about where run records live could take it (store_gap)
