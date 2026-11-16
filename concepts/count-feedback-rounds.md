---
name: Count the feedback rounds an agent needs
aliases: [turns to success, first-try success]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "scoring interactive or iterative work", conditions: "the feedback source must not leak the answer (an LLM simulator that sees the gold answer can)", evidence: "PERMA reports Turn=1 and Turn<=2 success; multi-domain tasks hurt first-turn success most", cost: "a capped feedback loop per task"}
relations:
  - {to: hidden-requirement-status, type: overlaps, why: "shared: a simulated user corrects the agent turn by turn; differs: this counts rounds, that one scores how each requirement surfaced"}
  - {to: feedback-names-the-failure, type: supports, why: "rounds needed measures how usable each piece of feedback is"}
---
Score how many correction rounds an agent needs before it succeeds (first try, within two), not only whether it ends correct. A final pass hides costly back-and-forth.

## Implementations
- notes/items/arxiv-org-abs-2603-23231.md: PERMA runs the agent against a simulated user that corrects it or stops, capped at 10 turns, and reports success at turn 1 and by turn 2

## History
- 2026-11-15 b2: created from PERMA
- 2026-11-15 b3: overlap added to hidden-requirement-status (pi-Bench)
