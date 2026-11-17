---
name: Set a turn budget from successful past runs
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap turns at 1.25x the p90 turn count of successful past tasks; a rule gate watches repeated failure signatures, then one redirect is given and a second stuck verdict ends the run.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: loopguard/; the stuck verdict comes from an LLM judge after the rule gate, its cost not reported
- conflicts with: loop-guard-rule-judge-backstop

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: conflicts line added: the released repo describes a 2.5x backstop and a redirect that never stops the turn
