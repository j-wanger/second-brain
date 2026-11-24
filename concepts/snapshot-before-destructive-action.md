---
name: Snapshot the current state before an action that destroys it
aliases: [before-restore checkpoint, undoable destructive action]
kind: pattern
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations:
  - {to: guard-the-boundary-out-of-reach, type: contrasts, why: "that one blocks an irreversible action with a check the actor cannot skip; this one makes the destructive action undoable instead"}
---
Before an action that discards current work, such as a restore that resets the branch and cleans files, save a checkpoint of the current state first, so the action itself can be undone.

## Implementations
- notes/items/gh-prateekmedia-pi-hooks.md: a worktree checkpoint restore first saves a before-restore checkpoint, then resets the branch and cleans new untracked files (read in code; the note flags reset --hard after a branch switch as a risk)
- notes/items/gh-nolabs-ai-nono.md: file rollback from content-addressed baseline and incremental snapshots in a Merkle tree, with walk budgets (2 GiB default) to bound large trees
- notes/items/gh-smtg-ai-claude-squad.md: pausing an agent commits its dirty work before the worktree is removed, keeping the branch, so nothing is lost (unmeasured)
- sources/repos/JunjieChen0__SimGlot.md: the fixed reward snapshots data, actions and user before replaying the reference solution to hash it, and restores them in a finally block
- sources/repos/earendil-works__gondolin.md: AGENTS.md forbids git checkout or restore on files without the user's approval, written after agents reset intentional working-tree changes; a prose rule, no checkpoint (the case to avoid, unmeasured)
- sources/repos/gastownhall__beads.md: before an LLM summary overwrites an old closed task, the original is archived so the compaction can be restored; a summary not shorter than the original is rejected (unmeasured)
- sources/repos/NousResearch__hermes-agent.md: before a curator pass rewrites skills in place, the live skills tree is snapshotted; one command restores it, and a rollback snapshots first so it can itself be undone (unmeasured)

## History
- 2026-11-16 f-b46: created (verifier b46, log 6742): the resolver's store_gap said no idea covers making a destructive action reversible by snapshotting first, which makes it new; the pi-hooks instance held here as an Implementations line and the technique checkpoint-before-restore dropped, since the idea now states it
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-16 b69: refined with Claude Squad; statement unchanged
- 2026-11-17 b75: three-phase-undoable-tools attached from CoAgent; statement unchanged
- 2026-11-17 b96: refined with the SimGlot repo; statement unchanged
- 2026-11-17 b122: refined with the Gondolin repo note; statement unchanged
- 2026-11-17 f-b122: verifier b122 (log 16985): Gondolin AGENTS.md line marked the case to avoid; agents resetting intentional changes is the failure the idea warns against, answered with prose, not a checkpoint; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-23 b181: refined with the Hermes Agent repo study; statement unchanged
