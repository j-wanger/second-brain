---
name: Resetting a debug loop's history helped weak models, not strong ones
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
  - {to: scaffolding-expires-with-the-model, as: evidence+}
  - {to: spend-before-the-run, as: evidence-}
---
Clearing history and restarting from the problem statement, same 6-attempt budget, raised weak models (72.6 to 82.3, 84.1 to 92.1, 54.3 to 62.8); strong models moved 0.6-3 points, two got worse. Tokens were similar or lower (108k to 89k).

## Sources
- notes/items/arxiv-org-abs-2506-18403.md: Table 2, HumanEval only, 9 models; no seeds, intervals or significance tests
- conflicts with: continuation-dominates-restart

## History
- 2026-11-16 b50: created from the Debugging Decay Index paper
