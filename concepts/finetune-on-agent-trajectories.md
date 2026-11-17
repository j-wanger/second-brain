---
name: Fine-tuning on agent trajectories can lift a smaller model a lot
aliases: [trajectory fine-tuning, rejection-sampling fine-tuning]
kind: pattern
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: mix-agent-training-data, type: supports, why: "both fine-tune a model on agent trajectories; that one says which sources to mix"}
  - {to: improve-scaffold-before-weights, type: contrasts, why: "that one prefers scaffold edits for traceable credit; here weight edits from a small trajectory set gave the gain"}
---
Fine-tuning a smaller model on agent trajectories, even a few hundred, from stronger models or its own test-passing runs, can raise its solve rate by many points. The gain was reported for one scaffold version and may differ on others.

## Implementations
- sources/repos/SWE-Gym__SWE-Gym.md: SWE-Gym fine-tunes 32B and 7B policies on trajectories sampled in its repository task environments, with OpenHands and MoatlessTools scaffolds
- bound: sources/repos/SWE-Gym__SWE-Gym.md: the OpenHands results come from one fork, and the authors expect notable differences on the latest version
- sources/repos/SWE-bench__SWE-smith.md: SWE-smith fine-tunes a 32B model on agent trajectories from synthesized bug tasks, with tooling to tag each trajectory resolved or not

## History
- 2026-11-17 b104: created from the SWE-Gym repo study; no idea stated that fine-tuning on a small trajectory set lifts an agent model
- 2026-11-17 b104: statement widened to any trajectory count after the SWE-smith repo study's 5k-trajectory result; refined with SWE-smith
