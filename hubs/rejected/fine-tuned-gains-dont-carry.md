---
type: problem
name: fine-tuned agent gains do not carry
---
When a model is fine-tuned on agent trajectories, its gain can hold only for the data sources, scaffold version or checks it was trained with, and a benchmark run inside that setting does not show it.

## Ideas that would sit under it
- finetune-on-agent-trajectories (trajectory fine-tuning lifts a smaller model, reported for one scaffold version)
- mix-agent-training-data (in-domain-only training data looks strong only on that domain)
- unverified-trajectories-still-teach (how much checking fine-tuning data needs, at small scale)

## Checked against
Closest existing hub, self-improvement-stalls: "When an agent searches over its own harness, prompts or code, it finds little real gain, or reports noise or an obvious fix as a gain." That sentence is about searching harness, prompts or code; weight fine-tuning on trajectories is neither, and its failure is a gain that does not transfer, not a search that finds none.

## History
- 2026-11-17 b104: written from the SWE-Gym repo study's store_gap

## Verifier b104 (2026-11-17)

Rejected: misleading-scores ("When a single reported score is taken at face value, it overstates the system...") covers a gain that holds only inside its training setting, and unverified-trajectories-still-teach already sits under unchecked-verdicts ("...wrong work passes and the loop stops early or learns from it"). The sentence also builds in a non-transfer cause that the SWE-Gym note contradicts ("SWE-Gym is also effective across agent scaffolds").

## Decision (2026-11-17 f-b104)

Rejected on the verifier's finding; the named ideas stay in their current hubs.
