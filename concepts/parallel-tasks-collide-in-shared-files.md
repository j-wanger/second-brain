---
name: Parallel agent tasks in one repository collide, often in shared bookkeeping files
aliases: [concurrent agent pull requests, lane merge conflicts]
kind: pattern
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: parallel writers conflict because each acts without the others' changes; differs: separate tasks on one repository, not several agents on one task"}
  - {to: note-what-the-record-lacks, type: overlaps, why: "shared: derived views such as generated docs are rebuilt, not committed; differs: here the cost of committing them is merge conflicts between parallel changes"}
  - {to: bind-check-to-hash, type: supports, why: "a clean merge is a new state no branch check saw, so the check must run on the merged commit"}
---
When agents work on separate tasks in one repository at once, their changes often conflict at merge, and many conflicts sit in shared bookkeeping (generated docs, ledgers, lockfiles), not source. Keep derived files uncommitted and check the merged result.

## Implementations
- notes/items/arxiv-org-abs-2607-04697.md: a clean textual merge is not evidence of a safe merge; build and semantic conflicts go unmeasured, so CI on the merge result stays the guard (unmeasured)
- notes/items/arxiv-org-abs-2607-04697.md: a union merge driver on a ledger with row IDs would hide two parallel writers claiming the same ID (unmeasured inference)
- notes/items/docs-gitlab-com-development-changelog.md: build a derived file such as a changelog or code map when someone reads it, from its record, and refuse a hand-written copy at the boundary (unmeasured)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study; no idea covered conflicts between parallel tasks (single-writer-agents is one task, and a verifier ruled cross-task ownership out of it); placed in missing-information as single-writer-agents is; hub proposal parallel-work-collides written
- 2026-11-16 b35: refined with GitLab's changelog docs; shared-changelog-conflicts (evidence+) and records-in-ci-data-built-on-read (technique) attached; statement unchanged
- 2026-11-16 b35: change-coupling-from-log (technique) attached from the Code Maat repo; statement unchanged
- notes/items/gh-ark0n-codeman.md: many agents share one checkout and rules such as never staging everything compensate; a worktree per lane is sounder (the note's view; the case to avoid, unmeasured)
- notes/items/gh-doorstop-dev-doorstop.md: Doorstop renders reports on request, ignores the output in git, and its check validates the item files rather than a committed copy (unmeasured)
- notes/items/gh-doorstop-dev-doorstop.md: highest-plus-one numbering collides across branches even with one file per item; Doorstop added a number server (the case to avoid)
- notes/items/gh-doorstop-dev-doorstop.md: order stored in each item spreads ordering conflicts across files, and one reorder touches all of them (the case to avoid)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study; no idea covered conflicts between parallel tasks (single-writer-agents is one task, and a verifier ruled cross-task ownership out of it); placed in missing-information as single-writer-agents is; hub proposal parallel-work-collides written
- 2026-11-16 b36: refined with Codeman; statement unchanged
- 2026-11-16 b36: refined with Doorstop (three lines); generated-docs-held-most-merge-hunks (evidence+) and render-derived-diff-for-review (technique) attached; statement unchanged
