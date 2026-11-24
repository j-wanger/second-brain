---
id: agent-memory/8
theme: agent-memory
question: When is a memory entry retired, and how is a cleanup judged?
principle: Retire a memory entry when outcomes with it are worse, never merely for going unused, and score each cleanup on wrongful removals as well as wrongful retentions.
check: 'Inspect the retirement rule, the last cleanup run''s report and the entries it retired. Met: retirement is triggered by outcome records tied to the entry (outcome charged to retrieved entries, or a with/without comparison); no rule retires on age or non-use alone; retired entries are marked retired whole, not rewritten; the cleanup report gives wrongful removals and wrongful retentions against a labelled set, and every required good entry in that set survived. Partial: retirement is outcome-based and both sides are reported, but there is no labelled set behind the counts, or a required good entry was removed. Gap: entries are retired on disuse or age alone, or the cleanup is scored on one side only (removals or retentions).'
status: proposed
ideas:
- note-is-a-bet
- selective-repair
loose: []
audit: passes
---
**Default:** Retire a memory entry when outcomes with it are worse, never merely for going unused, and score each cleanup on wrongful removals as well as wrongful retentions. Charge each task's outcome to the entries it retrieved, or compare paired runs with and without the entry; disuse or age may nominate a candidate but not retire it. Retire whole entries through [decision: "How is memory changed, and how are outdated entries kept from the agent?"], and check after each cleanup that every required good entry survived.
**Why:** A note is a bet on later usefulness that outcomes settle: one study charged task outcomes to retrieved records and deleted low scorers, pruning whole entries beat an accumulating store (64.0 vs 50.0) in one memory-collapse study, and transcripts show a rule's compliance and harm but not its gain, so deleting the most-ignored rule is blind to value (theory). Wiping the store passes a removal-only check, and collateral deletion of good entries is the common cleanup failure.
**Changes when:** Accumulation beats pruning on your eval (an accumulated playbook beat a prompt optimizer, and pruned lessons trailed unpruned memory in one ablation): prune less and re-test.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
