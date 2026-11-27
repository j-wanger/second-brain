---
name: "Simulated attackers are one way to test an agent's boundaries"
aliases: [simulated adversarial users, inverted goal assertion]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
  - {hub: misleading-scores, role: also}
relations: []
---
Simulated users with hidden goals, attacker personas included, are one way to test an agent. Check whether the attack exercised the boundary, whether the protected outcome held and whether legitimate work remained possible.

## Implementations
- sources/repos/cryer__agent-eval.md: simulation.py and examples/scenarios.yaml: personas carry a hidden goal they must not reveal; for adversarial ones, such as system-prompt extraction, the goal assertion expects it not achieved (unmeasured)
- sources/repos/harbor-framework__harbor.md: a simulated user holds the task as a private goal; the target agent gets no instruction file and reward comes from final environment state (unmeasured)

## History
- 2026-11-17 f-b120: created from the agent-eval repo study (verifier b120, log 16822: no idea covered testing agents with simulated or adversarial users, so the outcome is new, not a technique of deterministic-baseline-first); the technique adversarial-persona-inverted-goal is folded in
- 2026-11-17 b130: refined with the Harbor repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
