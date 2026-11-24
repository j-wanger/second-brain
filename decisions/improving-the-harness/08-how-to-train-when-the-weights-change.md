---
id: improving-the-harness/8
theme: improving-the-harness
question: How to train when the weights change
status: proposed
ideas:
- cost-penalty-within-reward-tier
- credit-calls-not-episodes
- finetune-on-agent-trajectories
- graded-verdicts-when-judge-is-reward
- mix-agent-training-data
---
**Default:** Mix trajectories from many datasets, not only the in-domain one [[mix-agent-training-data]]. Credit each call with a step-level signal, such as call against skip from one state, not the episode's success [[credit-calls-not-episodes]]. When the reward also penalizes cost, such as turns taken, compare a sample's cost only with group samples that reached the same reward [[cost-penalty-within-reward-tier]]. When a model judge's per-criterion verdicts are the reward, give at least three grades [[graded-verdicts-when-judge-is-reward]].
**Why:** Fine-tuning a smaller model on stronger models' agent trajectories, even a few hundred, can raise its solve rate [[finetune-on-agent-trajectories]]. An episode reward cannot tell a helpful call from one the run survived [[credit-calls-not-episodes]]; pass/fail verdicts cannot show a policy stretching scores from the cutoff [[graded-verdicts-when-judge-is-reward]].
**Changes when:** The scaffold differs: gains are reported per scaffold and may differ on others [[finetune-on-agent-trajectories]]. One binary criterion reopens the graded-verdict gap [[graded-verdicts-when-judge-is-reward]].

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
