---
name: A privileged screen saved rollouts in one environment and failed in another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Screening repairs by a planner's privileged action, then running the deployed agent on survivors only, came within 0.009 of full selection with 19% of its rollouts in ALFWorld. In WebShop it lost up to 0.26.

## Sources
- sources/repos/lyj20071013__repairs-for-whom.md: manuscript; screen fixed on gridworld and motivated by an ALFWorld observation; cost counts deployed-agent rollouts only

## History
- 2026-11-18 b139: created from the Repairs for Whom repo
