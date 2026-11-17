---
name: Stop-and-overlay-restart raised resolve at a token cost; cold restart did not
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
At a 25% false-positive budget, stopping predicted failures and restarting with an edit overlay raised resolve from 66.6% to 71.8%, against 66.8% with cold restart, at +43.8% net tokens; at 10% it gave +3.2 points for +30%.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart Tables 1 and 3, Qwen3.6-27B; one scaffold (mini-swe-agent), one benchmark, 100 instances x 5 seeds, exact McNemar on paired trajectories

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
