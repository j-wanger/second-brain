---
name: Set a turn budget from successful past runs
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
  - {to: size-the-step-cap, as: technique}
---
Cap turns at 1.25x the p90 turn count of successful past tasks; a rule gate watches repeated failure signatures, then one redirect is given and a second stuck verdict ends the run.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: loopguard/; the stuck verdict comes from an LLM judge after the rule gate, its cost not reported
- notes/items/gh-microsoft-tokeneconomizer.md: the repo's rule gate fires at 18+ calls with one repeated failure or 8+ errors, the judge needs 0.7 confidence, and a hard backstop the judge cannot veto sits at 2.5x the p90 good-run turns; in the plugin a second verdict only tells the person

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: conflicts line added: the released repo describes a 2.5x backstop and a redirect that never stops the turn
- 2026-11-16 f-b53: conflicts line removed and a Sources line from the TokenEconomizer repo added (verifier b53, logs 8003, 8004): a 2.5x backstop can sit beside the 1.25x budget, and the paper note already says the plugin only notifies
- 2026-11-19 f-b168: verifier b168 (log 22431): attached to size-the-step-cap as technique: it sets the cap from successful runs' turn counts, the idea's own rule; kept on limits-outside-the-agent
