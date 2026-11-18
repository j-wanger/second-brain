---
name: A per-category bandit had about half a global bandit's regret in a synthetic simulation
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence+}
---
In an offline synthetic routing simulation, a Thompson bandit keeping per-category success statistics reached cumulative regret 200.1 against 380.8 for a global bandit. The authors say only the direction transfers, not the size.

## Sources
- sources/repos/loversky02__Agent-as-a-Router.md: offline mock simulation table; synthetic task stream with strong per-category structure, mock providers, no trial count or seeds reported

## History
- 2026-11-18 f-b139: created (verifier b139, log 19069): the bandit-versus-bandit simulation is a different measured result from the LLM router's 61.3 to 28.9 drop, moved off that finding's Sources line
