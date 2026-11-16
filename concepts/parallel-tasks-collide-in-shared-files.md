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
- notes/items/gh-protocolbuffers-protobuf-blob-main-ci-push-auto-update-sh.md: generated files stay committed, but pull requests skip the staleness check, a bot regenerates them on main after each merge, and a scheduled run enforces the check as backstop (unmeasured)
- notes/items/gh-twisted-towncrier.md: a changelog every change edited is replaced by one fragment file per change; only the release step writes the compiled file (unmeasured in the tool)
- notes/items/gh-twisted-towncrier.md: git's union merge on a shared table would keep both versions of an edited row and create duplicate IDs (unmeasured inference)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study; no idea covered conflicts between parallel tasks (single-writer-agents is one task, and a verifier ruled cross-task ownership out of it); placed in missing-information as single-writer-agents is; hub proposal parallel-work-collides written
- 2026-11-16 b38: refined with protobuf's post-merge regeneration script; post-merge-regeneration-costs (evidence+) attached; statement unchanged
- 2026-11-16 b38: refined with towncrier; merge-replay-conflicts-by-file and fragments-clear-appends-not-edits (evidence+), per-change-fragments-compiled-once and replay-merges-to-count-conflicts (techniques) attached; statement unchanged
- 2026-11-16 b38: refined with towncrier; union-merge line from a second source; statement unchanged
