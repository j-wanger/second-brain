---
name: Per-category success statistics halved a router's regret against simulated models
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
Routing 500 held-out tasks among simulated models, an LLM router's cumulative regret fell from 61.3 to 28.9 when its prompt held per-category success rates; without them it was near random (68.8). The routed-to models were mocks.

## Sources
- sources/repos/loversky02__Agent-as-a-Router.md: README live eval; one claude-haiku-4-5 router run; routed-to models are mock simulators with known success probabilities; the paper reports +15.3%
- sources/repos/loversky02__Agent-as-a-Router.md: offline simulation: a per-category Thompson bandit's regret was 200.1 against 380.8 for a global one; the authors say only the direction transfers, not the size

## History
- 2026-11-18 b139: created from the Agent-as-a-Router re-implementation repo study
- 2026-11-18 b139: second Sources line, the offline bandit simulation from the same repo
