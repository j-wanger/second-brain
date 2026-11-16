---
type: project
name: na-na
aliases: []
---
Jake's private sandbox for one question: what context makes a coding agent do good work? Evolutionary search over context elements (genes), scored on hidden planted bugs. Tracks: test designer, builder, harness. Paused 2026-11. Separate from nana-pi.

## Concepts
- verbal-reflection-on-failure: Reflect in words after a failure
- independent-verifier: The checker must be independent of the maker
- small-always-loaded-layer: Keep the always-loaded layer small
- memory-pressure-warning: Warn the agent before its context fills
- deterministic-memory-validator: Check memory rules with code, not a model
- stateless-subagents: Subagents start without memory
- self-correction-needs-external-signal: Self-correction needs an external signal
- induce-routines-from-successes: Distill reusable lessons from successful runs
- abstract-over-concrete-memory: Abstract memory transfers, concrete memory misleads
- deterministic-baseline-first: Try the deterministic version before the model
- raw-value-summary-key: Store raw text; use summaries only to find it
- separate-retrieval-from-use: Score finding separately from using
- planted-ground-truth: Plant known items to score exactly
- note-per-item-before-answer: Take a note on each retrieved item before answering
- abstain-when-unsupported: Say it is missing instead of inventing it
- ablation-ladder: Add one ingredient at a time to see what helps
- freeze-memory-before-scoring: Keep evaluation data out of what the agent learns or sees
- precompute-before-the-question: Digest the context before the question arrives
- note-is-a-bet: A note is a bet on future usefulness
- experience-copying: Agents copy retrieved past cases, errors included
- distractor-probe: Add one irrelevant item and measure the damage
- no-weighted-composite-score: Score per class, not one combined number
- checkpoint-at-milestones: Checkpoint progress at milestones, read it on resume
- note-what-the-record-lacks: Note only what the primary record cannot show
- memory-timing-schedule: When memory is used is a design choice of its own
- shift-ground-truth-and-retest: Change the ground truth, then retest
- feedback-names-the-failure: Feedback names what failed, not just a score
