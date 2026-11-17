---
name: Handoff-text features collapsed a router's saving; hidden-state features helped slightly
kind: finding
attached_to:
  - {to: route-on-early-turn-evidence, as: evidence-}
---
At a matched solve rate, a router on task text saved 30.5% of cost per solve; adding the search agent's hidden state raised it to 34.3%, while adding its handoff text collapsed it to 8.0% and 9.4%.

## Sources
- sources/repos/TransformerOptimus__superscout.md: SuperScout calibration, offline simulation on 99 labelled tasks; hidden-state AUC 0.600 against 0.510 for handoff text; the hidden-state gain held in only three of five folds

## History
- 2026-11-17 b107: created from the SuperScout repo study
