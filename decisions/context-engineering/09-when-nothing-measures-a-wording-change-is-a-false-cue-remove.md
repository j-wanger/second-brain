---
id: context-engineering/9
theme: context-engineering
question: When nothing measures a wording change, is a false cue removed or an instruction added?
principle: When nothing measures how a wording change alters behaviour, fix a failure caused by a false cue by removing the cue, not by adding an instruction.
check: 'From version history, list the instruction edits made to fix a failure without a recorded behaviour check, with the maintainer note naming each one''s target failure. Met: every such edit whose failure is traced to a false cue removed or reworded the cue rather than adding a line, and each removal carries a named person''s approval. Partial: one false-cue failure was fixed by adding a line beside the cue, or a removal lacks its failure note. Gap: more than one false-cue failure was fixed by adding lines, or a cue was removed with neither a person''s approval nor a behaviour check.'
status: proposed
ideas:
- remove-false-cue-before-adding-instruction
loose: []
audit: open
---
**Default:** When nothing measures how a wording change alters behaviour, fix a failure caused by a false cue by removing the cue, not by adding an instruction. A false cue is wording that steers the agent wrong, such as an ambiguous clause, or naming a tool the agent should avoid, which raises its salience. The removal is still a cut and passes [decision: "Who may delete or cut instruction text, and on what evidence?"]: with no behaviour check available, a person approves it, and the cue's target failure is recorded as its traceable reason (that decision requires no per-line note).
**Why:** An added instruction brings new wording that can steer the agent in ways nobody checked, while a removal takes away wording already traced to steering it wrong. A removal is not behaviourally safe: it changes the input too and can drop a constraint or a useful distinction, which is why it still passes the deletion gate. One subagent status note had two tried instructions cut and never names the tool the parent is steered away from, since naming it raises its salience; in one workflow tool, models read help text as skill calls because of an ambiguous clause, and the fix removed the clause rather than adding guidance (both unmeasured).
**Changes when:** A behaviour check measures the wording change: test the added instruction and keep it on its result rather than preferring removal; the deletion gate still holds.

## Open
- Cross-reference changed 2026-11-26 for the owner-approved context-engineering/2 (sources/owner/2026-11-26-walkthrough-context-engineering-2-editing-instructions.md): it no longer requires per-line maintainer notes. Flagged for this decision's own turn, not adopted here: this check still expects a failure note per edit and scores a missing one as Partial. The removal-first policy itself is unadopted and pending.
- Checker: The check is not concrete pass/fail. Met does not require each edit's failure note, but Partial lists 'a removal lacks its failure note', so a system with every false-cue fix removed and approved but
- Checker: Met accepts an edit that 'removed or reworded the cue'. The idea says only to prefer removing a false cue to adding an instruction. A rewording can add new wording, and so new behaviour, which is the
- Conflict (context-engineering/9 vs improving-the-harness/1): A recurring failure is traced to an ambiguous clause in a skill, and no behaviour check exists. context-engineering/9 says to remove the clause with a named person's approval. improving-the-harness/1 says to edit only lines that a recorded failing-versus-passing run contrast implicates, and its check scores a prompt edit without that recorded comparison as PARTIAL. The person-approved removal context-engineering/9 requires is downgraded by improving-the-harness/1.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-24: corrected after independent review: dropped the claim that removing a cue cannot induce new behaviour; the preference for removal over addition stays, with the removal's own risk stated and left to the deletion gate
- 2026-11-26: cross-reference to context-engineering/2 corrected; per-edit failure-note scoring flagged for this decision's turn; audit stays open.
