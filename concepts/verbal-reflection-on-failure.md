---
name: Reflect in words after a failure
aliases: [verbal reinforcement, self-reflection]
kind: process
io: {input: "failed attempt + failure signal", operation: "model writes a few sentences on why it failed", output: "diagnosis placed in the next attempt's context"}
state: proposed
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "turning a fail signal into usable advice for the next try", conditions: "needs an external pass/fail signal", evidence: "Reflexion: HumanEval +11, AlfWorld +22%, HotPotQA +8 over replay; ablation is 50 problems, single run", cost: "one extra short model call per failed attempt"}
  - {hub: na-na, edge: applies_to, part: "builder gene: reflect after failed test run", conditions: "test whether modern models still gain over raw test output", evidence: "proposed in source, unmeasured", cost: "one prompt template"}
relations:
  - {to: self-correction-needs-external-signal, type: supports, why: "reflection only helps when paired with a test signal"}
---
After a failed attempt, have the agent write a short diagnosis of why it failed and give that, not the raw log alone, to the next attempt. Learning happens in the prompt, not the weights.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion writes a few sentences of first-person diagnosis after failed tests and puts it in the next retry's context

## History
- 2026-11-15 b1: created from Reflexion
