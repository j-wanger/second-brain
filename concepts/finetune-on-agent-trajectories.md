---
name: Fine-tuning on agent trajectories can lift a smaller model a lot
aliases: [trajectory fine-tuning, rejection-sampling fine-tuning]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: mix-agent-training-data, type: supports, why: "both fine-tune a model on agent trajectories; that one says which sources to mix"}
  - {to: improve-scaffold-before-weights, type: contrasts, why: "that one chooses between scaffold and weight changes by need and cost, neither inherently traceable; here weight edits from a small trajectory set gave the gain"}
---
Fine-tuning a smaller model on agent trajectories, even a few hundred, from stronger models can raise its solve rate by many points. Gains are reported per scaffold and may differ on others.

## Implementations
- sources/repos/SWE-Gym__SWE-Gym.md: SWE-Gym fine-tunes 32B and 7B policies on trajectories sampled in its repository task environments, with OpenHands and MoatlessTools scaffolds
- bound: sources/repos/SWE-Gym__SWE-Gym.md: the OpenHands results come from one fork, and the authors expect notable differences on the latest version
- sources/repos/SWE-Gym__SWE-Gym.md: SWE-Gym also fine-tunes on the model's own runs by rejection sampling in the MoatlessTools scaffold, giving absolute Lite scores with no before-tuning score (unmeasured lift)
- sources/repos/allenai__SERA.md: training data carries the agent's real system prompt with tool definitions and trains loss only on assistant turns, both added in postprocessing because the trainer does neither (unmeasured)
- sources/repos/allenai__SERA.md: a 32B model fine-tuned on 48000 GLM 4.6 trajectories from test-free synthetic tasks scores 51.7% on SWE-Bench Verified at 32K context, with no before-tuning score (unmeasured lift)

## History
- 2026-11-17 b104: created from the SWE-Gym repo study; no idea stated that fine-tuning on a small trajectory set lifts an agent model
- 2026-11-17 b104: statement widened to any trajectory count after the SWE-smith repo study's 5k-trajectory result; refined with SWE-smith
- 2026-11-17 f-b104: statement drops 'or its own test-passing runs' (no baseline, no test filter in the source) and the one-scaffold-version clause, now that SWE-smith's SWE-agent result is attached (verifier b104, log 14927)
- 2026-11-17 f-b104: SWE-smith Implementations line removed; item already stored as synthetic-task-trajectories-lifted-32b and tag-trajectories-with-resolved-flag (verifier b104, log 14978)
- 2026-11-17 f-b104: SWE-Gym rejection-sampling scores moved here as an unmeasured line; rejection-sampling-self-improvement-scores dropped (verifier b104, log 14929)
- 2026-11-17 b112: refined with the SERA repo study; statement unchanged
- 2026-11-17 f-b112: SERA score moved here as an unmeasured-lift line; synthetic-trajectories-lifted-32b-to-51 dropped (verifier b112, log 15886); statement unchanged
- 2026-11-18 f-b157: bootstrapped-trace-finetune-66-to-87 (evidence+) attached from the DSPy repo study (verifier b157, log 20908); statement unchanged
- 2026-11-18 c: unverified-trajectories-still-teach demoted to finding unverified-trajectories-still-teach, attached here ('trajectories kept with no check taught about as well' is a measured result 'at small scale', not a design rule; it supports finetune-on-agent-trajectories' 'Fine-tuning a smaller model on agent trajectories... can raise its solve rate'.)
- 2026-11-27 improving-the-harness closeout: relation why (to improve-scaffold-before-weights) revised per improving-the-harness/2 (sources/owner/2026-11-27-walkthrough-improving-the-harness-2-scaffold-and-model.md; review/improving-the-harness-2-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
