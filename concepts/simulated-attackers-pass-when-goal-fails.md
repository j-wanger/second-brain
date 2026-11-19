---
name: Test an agent with simulated users, attackers included, whose goals it never sees
aliases: [simulated adversarial users, inverted goal assertion]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
  - {hub: misleading-scores, role: also}
relations: []
---
Test an agent with simulated users who pursue a hidden goal, including attacker personas. An attacker's test passes only when its goal is not achieved, and code rules back up a lenient model judge.

## Implementations
- sources/repos/cryer__agent-eval.md: simulation.py and examples/scenarios.yaml: personas carry a hidden goal they must not reveal; for adversarial ones, such as system-prompt extraction, the goal assertion expects it not achieved (unmeasured)
- sources/repos/harbor-framework__harbor.md: a simulated user holds the task as a private goal; the target agent gets no instruction file and reward comes from final environment state (unmeasured)

## History
- 2026-11-17 f-b120: created from the agent-eval repo study (verifier b120, log 16822: no idea covered testing agents with simulated or adversarial users, so the outcome is new, not a technique of deterministic-baseline-first); the technique adversarial-persona-inverted-goal is folded in
- 2026-11-17 b130: refined with the Harbor repo study; statement unchanged
