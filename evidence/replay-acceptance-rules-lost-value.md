---
name: Replay acceptance rules and log-reading judges picked poor repairs
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Even on the deployed agent's own rollouts, published repair acceptance rules (2-of-3 replays, single-replay flip) lost 0.23-0.43, since they do not rank what they accept. In ALFWorld a log-reading judge lost 0.53, the deployed model as judge 0.74.

## Sources
- sources/repos/lyj20071013__repairs-for-whom.md: manuscript; screened pools (34 gridworld, 30 ALFWorld failures where some single-step repair helps); 7-8B open models; bias-corrected 90% intervals

## History
- 2026-11-18 b139: created from the Repairs for Whom repo
