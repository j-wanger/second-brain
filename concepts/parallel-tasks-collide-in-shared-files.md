---
name: Parallel agent tasks in one repository collide at merge, in source and in shared bookkeeping files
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
When agents work on separate tasks in one repository at once, their changes often conflict at merge, both in source and in shared bookkeeping files (generated docs, ledgers, lockfiles). Keep derived files uncommitted and check the merged result.

## Implementations
- notes/items/arxiv-org-abs-2607-04697.md: a clean textual merge is not evidence of a safe merge; build and semantic conflicts go unmeasured, so CI on the merge result stays the guard (unmeasured)
- notes/items/arxiv-org-abs-2607-04697.md: a union merge driver on a ledger with row IDs would hide two parallel writers claiming the same ID (unmeasured inference)

## History
- 2026-11-16 b33: created from the agent pull-request conflict study; no idea covered conflicts between parallel tasks (single-writer-agents is one task, and a verifier ruled cross-task ownership out of it); placed in missing-information as single-writer-agents is; hub proposal parallel-work-collides written
- 2026-11-16 f-b33: statement's second clause made neutral (verifier b33, log 4360): the public data has source as 84.4% of conflicted files (66% without two outlier pairs), and the bookkeeping majority comes from one repository; agent-pr-conflicts-mostly-source attached as evidence-
