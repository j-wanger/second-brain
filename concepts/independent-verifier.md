---
name: The checker must be independent of the maker
aliases: [separate tester]
kind: principle
parent: null
hubs:
  - {hub: agent-verification, edge: used_for, part: "who decides the output is correct", conditions: null, evidence: "Reflexion self-written tests: 16.3% false-pass on MBPP vs 1.4% HumanEval; MBPP result below baseline", cost: "a second agent or held-out tests"}
relations: []
---
Whoever judges whether work is right, including whether it is done, should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion's same-model tests passed wrong code (false positives), ending retries with wrong answers
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: stored "verify your work" lessons led to shallow self-checks and missed specs (false validation confidence)
- child: self-correction-needs-external-signal (the same rule when an agent revises or learns from its own runs)
- child: grade-by-world-evidence (grade by side effects, not the agent's account)
- child: audit-judge-against-humans (measure a model grader against independent labels)
- bound: notes/items/arxiv-org-abs-2605-14678.md, notes/items/arxiv-org-abs-2606-13174.md: pi-Bench and TellOnce use one model as judge, simulated user and learner or contestant, so gains may be a shared-judge effect
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros: a multi-model review panel still shares blind spots with the agent it reviews (authors' limitation); only the parent commits subagent patches after checking hashes and protected paths

## History
- 2026-11-15 b1: created from Reflexion
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a lesson telling the maker to self-check can lower quality
- 2026-11-15 b2: grade-by-world-evidence placed as child
- 2026-11-15 s1: "decides work is done" widened to "judges whether work is right", so self-correction-needs-external-signal becomes its child; project content moved to consumption layer
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; a grader that is also a contestant is the maker judging itself
- 2026-11-15 b3: audit-judge-against-humans placed as child
- 2026-11-15 b3: refined with TellOnce; statement unchanged; another circular grading setup
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; model reviewers of a model share blind spots; pi-Bench and TellOnce shared-judge lines combined
