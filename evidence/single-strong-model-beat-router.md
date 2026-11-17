---
name: One stronger model beat a router on agentic coding
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence-}
---
On 176 agentic coding tasks, GPT-5.4 alone resolved 75.0%, beating a per-task router's 62.50; ranking followed base capability.

## Sources
- notes/items/arxiv-org-abs-2606-22902.md: Appendix D.7, a later run on the same out-of-distribution set

## History
- 2026-11-17 b81: created from the Agent-as-a-Router paper (CodeRouterBench)
- 2026-11-17 f-b81: moved from route-on-early-turn-evidence to match-compute-to-difficulty (verifier b81, log 12305): the router does not route on early-turn evidence, so its loss limits per-task choice in general
