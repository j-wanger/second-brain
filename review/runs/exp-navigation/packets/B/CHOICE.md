# Checkpoint B: choice (for review before any plan runs)

## Chosen parent state

nana-pi `89afbe5598bd0ded716df1fe8c57515122f4fda6` (main, 2026-11-07 05:09 -0500, "leak-guard: review brief 2").

This is the last main commit before the 2026-11-07 reduction work began. The next main commit is `37edb726` (10:18 -0500, "one-reviewer: plan and removal map"), the first lane of the reduction. Main is linear between the two.

## The decision

What nana-pi does with its knowledge-delivery and memory capabilities: the knowledge index and explicit `nana-knowledge query`, the automatic pi pull (`before_agent_start` extension), and the memory factory (making at every land and at Claude Code session end, model shaping, owner-reviewed curation, the private owner profile and project store, the outcome meter and replay instruments, and the held seat memory push).

The anchors named in DESIGN.md (`9904272a` cut the pi pull, `656d91e2` paused automatic memory runs, both 2026-11-07 evening; `55d0f9f9` removed the paused factory, 2026-11-09) are executions of this decision, not the decision itself.

## Why this point and not just before 9904272a

The records place the decision about 10 hours before `9904272a`:

- `docs/plan/memory-cuts.md` (commit `3ed951fe`, 20:26 -0500) opens: "The owner's batch-2 picks, 2026-11-07, from the seat's evidence inventory: 'Cut pull, pause factory'". The plan executes a pick already made.
- `docs/plan/bench-retire.md` (commit `a562ff9a`, 11:31 -0500) already cites the "batch-2 pick" and the "seat inventory, 2026-11-07".
- The owner-answer log (`~/nana-records/nana-pi/seat/rethink/owner-answers.tsv`, lines 32-33) has the reduction reading picked at 2026-11-07T15:05Z and batch 1 at 15:06Z (10:05-10:06 -0500). A later analysis of owner words dates the batch-2 answer to 15:51Z (10:51 -0500).

The parent of `9904272a` is `85ca2b75` (19:51 -0500). At that state the pull and factory pick had already been made, and the codebase already held the results of sibling reduction cuts (one reviewer, desk page, hive city, bench runners, review paperwork, part of setup-retire). Their plans name the batches. A planner given that state would see the direction already taken. `89afbe55` is the code state the owner and seat had when the pick was made: knowledge pull and memory factory fully wired, with nothing yet cut.

## Owner reduction directive: included, flagged

The owner's directive ("start doing a reduction process on nana-pi, I want to cut down the extra unnecessary machineries while maintaining the core functionality and capability") is dated 2026-11-07. It survives only as a quote in the one-reviewer plan (`37edb726`, 10:18 -0500), after the parent commit. Its exact time is unknown, but it must predate the 15:05Z answer that responds to it, and no main commit falls between the parent and that answer. So it was given against this same code state and before any pick. I included it in the packet, labelled with its source, because it is the owner intent the decision answered, and leaving it out would misstate the situation. **Reviewer call:** if the rule "quote dated before the parent state" is read strictly by commit time, drop that one statement (packet.md, Owner statements, item O-R). The batch picks themselves, the seat's inventory and its recommendations are all excluded.

## Records used

nana-pi git, all read at `89afbe55` unless noted:
- `OBJECTIVE.md`, `HANDOFF.md`, `AGENTS.md`, `package.json`, `REQUIREMENTS.md` / `docs/requirements-tree.md`
- `docs/memory-factory-design-2026-10-31.md`
- `docs/sessions/2026-10.md` (holds entries through 2026-11-07): 10-09 knowledge ruling and uplift measurement, 10-17 to 10-25 knowledge reliability lanes, 10-31 to 11-06 memory, anatomy and context entries
- `docs/reviews/knowledge-uplift-2026-10-09/README.md`, `docs/reviews/seat-pull-off-2026-11-06/plan.md`, `docs/reviews/seat-memory-push-2026-11-01/plan.md`, `docs/reviews/memory-curation-2026-11-02/plan.md`
- `docs/known-bugs/FEAT-003.md`, `FEAT-004.md`, `FEAT-040.md` to `FEAT-043.md` (line counts and selected lines)
- `packages/nana-knowledge/README.md`, `packages/nana-pack/README.md`, `packages/nana-pack/bin/nana-land.mjs`, `packages/nana-pack/lib/memory-*.mjs`, `packages/nana-setup/claude/hooks/nana-memory-end.mjs`, `packages/nana-setup/lib/install-check-config.mjs`, `packages/nana-setup/claude/rules/nana-seat.md`, `packages/nana-pack/rules/nana-rulings.md`
- Used only to locate the decision (contents not in the packet): commits `9904272a`, `656d91e2`, `55d0f9f9`, `3ed951fe`/`42bf0800` (`docs/plan/memory-cuts.md`), `a562ff9a`/`85ca2b75` (`docs/plan/bench-retire.md`, `desk-page-retire.md`, `hive-retire.md`), `37edb726` (`docs/plan/one-reviewer.md`, source of the directive quote), `docs/reviews/README.md` at HEAD (archive anchors)

nana-records:
- `nana-pi/seat/rethink/owner-messages.tsv`: timestamped owner messages. Only messages dated before 2026-11-07T10:09Z (the parent commit) are quoted. This is a later extraction from transcripts, but each line carries its original timestamp.
- `nana-pi/seat/rethink/owner-answers.tsv`: used only to date the batch answers (not quoted in the packet).
- `nana-pi/seat/assessment-2026-11-12/work2/plans-and-owner-words.md`: a later analysis, used only to cross-check dates of owner words (10-31, 11-01, 11-04) that I then quoted from owner-messages.tsv. None of its conclusions are in the packet.

Not opened: `~/second-brain/consumption/projects/nana-pi/`, `nana-records/nana-pi/architect-redesign/`, `architect-on-demand/`.

## What could not be reconstructed

- The seat's 2026-11-07 evidence inventory, which framed the batch options, is not in either repository. Batch option texts survive only as fragments in later records. This does not matter for the packet, since they are part of the decision and excluded.
- The memory replay's result. A later record says the replay ran once on 2026-11-02 at USD 93.54. No result is recorded at the parent state, and the HANDOFF still lists delivery as building. The packet marks this as unknown.
- Counts of real use for the pi pull (686 log entries could not be matched to transcripts) and of owner-profile reads.
- The text of GitHub issues (#293, #342 and others) and the na-na project records. The packet cites only what the repo records say about them.
