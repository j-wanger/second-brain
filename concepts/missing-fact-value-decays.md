---
name: A missing fact loses value as the agent commits to actions
aliases: [clarification timing, commitment model, late information can hurt]
kind: principle
parent: ask-before-acting-when-ambiguous
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: memory-timing-schedule, type: borrows_from, why: "when information reaches the agent is a schedule choice; here the right schedule depends on the kind of fact"}
status: dropped
demoted_to: missing-fact-value-decays
---
Applied to when a missing fact arrives: its value falls as the agent commits actions that depend on it. Goal facts lost value fast, and in one study a very late fact did worse than none.

## Implementations
- notes/items/arxiv-org-abs-2605-07937.md: give goal-like context (intent, what done means) at the start; input-like context (file locations, example data) can wait for a request (the note's inference)

## History
- 2026-11-16 b63: created from the clarification-timing paper, as a child of ask-before-acting-when-ambiguous (adds why the question must come before acting, and how fast each kind of fact loses value)
- 2026-11-17 f-b63: statement reworded (verifier b63, logs 9823, 9826): 'input facts slowly' was the paper's model prediction, not its measured curve; clause dropped; late-input-fact-worse-than-none also attached as evidence- (input facts did not lose value slowly, which the inferred Implementations line still leans on)
- 2026-11-18 c: demoted to finding missing-fact-value-decays on ask-before-acting-when-ambiguous: A measured result ('in one study a very late fact did worse than none'), opening 'Applied to when a missing fact arrives'; it supports raising the gap 'before acting' as ask-before-acting-when-ambiguous says.
