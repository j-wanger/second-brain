---
name: Unverified agent trajectories can still teach a fine-tuned model
aliases: [soft verification, verification-free SFT data, noisy imitation data]
kind: tradeoff
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: self-correction-needs-external-signal, type: contrasts, why: "that one says unchecked labels poison what an agent learns from its own runs; here a student fine-tuned on weakly checked teacher runs did about as well"}
status: dropped
demoted_to: unverified-trajectories-still-teach
---
For a coding agent's fine-tuning data, trajectories kept with no check taught about as well as ones kept only when a second rollout reproduced the patch (self-agreement, not tested correctness), at small scale. Scorers that grade may differ (inferred).

## Implementations
- notes/items/gh-allenai-sera.md: SERA keeps teacher trajectories by patch agreement between two rollouts, with no tests run anywhere
- bound: notes/items/gh-allenai-sera.md: patch agreement used as a gate would reward copying the same edit and punish legitimate alternative fixes (inferred)

## History
- 2026-11-17 b75: created from SERA; no idea covered how much verification fine-tuning data needs
- 2026-11-17 b75: evidence attached from the SERA paper; statement unchanged
- 2026-11-17 f-b75: statement reworded (verifier b75, log 11598): the strictest arm was patch self-agreement, never tested correctness, and the scorer caveat is the note's inference
- 2026-11-17 f-b75: filtered-training-tasks-raised-resolve attached as evidence- (verifier b75, log 11583); the reworded statement claims only the self-agreement comparison
- 2026-11-17 b100: refined with the SkyThought repo study; statement unchanged
- 2026-11-17 f-b100: SkyThought line removed (verifier b100, log 14480): reasoning-trace distillation is outside this idea's scope of coding-agent trajectories; statement unchanged
- 2026-11-18 c: demoted to finding unverified-trajectories-still-teach on finetune-on-agent-trajectories: 'trajectories kept with no check taught about as well' is a measured result 'at small scale', not a design rule; it supports finetune-on-agent-trajectories' 'Fine-tuning a smaller model on agent trajectories... can raise its solve rate'.
